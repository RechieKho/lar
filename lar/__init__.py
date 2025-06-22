from docling_core.types.doc import ImageRefMode
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption
from pathlib import Path

source = "https://arxiv.org/pdf/2408.09869"  # document per local path or URL

pipeline_options = PdfPipelineOptions()
pipeline_options.images_scale = 2.0
pipeline_options.generate_page_images = True
pipeline_options.generate_picture_images = True
converter = DocumentConverter(
    format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
)
result = converter.convert(source)
result.document.save_as_markdown("docling_report.md", artifacts_dir=Path(__file__).parent / "artifacts", image_mode=ImageRefMode.REFERENCED)  # save to file

# Please do chunking as well: https://github.com/docling-project/docling/blob/main/docs/examples/hybrid_chunking.ipynb