"""Afprøv en lokal dokumentmodel på én side uden at erstatte standardudtrækket."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import time
from convert import ROOT, DEFAULT_RUNTIME, runtime_settings, sha256


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--page', type=int, required=True)
    args = parser.parse_args()
    runtime_settings(DEFAULT_RUNTIME)
    import torch
    from docling.datamodel.accelerator_options import AcceleratorOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import VlmPipelineOptions
    from docling.datamodel import vlm_model_specs
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.pipeline.vlm_pipeline import VlmPipeline

    out = ROOT / 'private-literature/derived/granite-probe' / sha256(args.pdf)[:16] / f'page-{args.page:04}'
    if out.exists():
        raise RuntimeError(f'Existing probe preserved: {out}')
    options = VlmPipelineOptions()
    options.accelerator_options = AcceleratorOptions(device='cuda', num_threads=4)
    options.vlm_options = vlm_model_specs.GRANITEDOCLING_TRANSFORMERS.model_copy(deep=True)
    options.generate_page_images = True
    options.generate_picture_images = True
    options.enable_remote_services = False
    options.allow_external_plugins = False
    converter = DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_cls=VlmPipeline, pipeline_options=options)})
    started = time.monotonic()
    result = converter.convert(args.pdf, page_range=(args.page, args.page))
    out.mkdir(parents=True)
    result.document.save_as_markdown(out / 'candidate.md')
    result.document.save_as_json(out / 'candidate.json')
    metadata = {'source': str(args.pdf), 'source_sha256': sha256(args.pdf), 'pdf_page': args.page,
                'model': 'ibm-granite/granite-docling-258M', 'status': result.status.value,
                'seconds': round(time.monotonic() - started, 2),
                'peak_gpu_allocated_mb': round(torch.cuda.max_memory_allocated() / 1024**2),
                'docling': importlib.metadata.version('docling'), 'quality': 'unverified_candidate_not_merged'}
    (out / 'probe.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    print(json.dumps(metadata), flush=True)


if __name__ == '__main__':
    main()
