from lar.singleton import Singleton
from pathlib import Path
import os
from docling_core.types.doc import ImageRefMode
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

class PDFPreprocessor(metaclass=Singleton):
    """
    A PDF document preprocessor with cached results.
    """

    PREPROCESSOR_DIR_PATH = Path(__file__).parent / 'pdf_preprocessor.d.local'

    def __init__(self, image_scale=2.0):
        pipeline_options = PdfPipelineOptions()
        pipeline_options.images_scale = image_scale
        pipeline_options.generate_page_images = True
        pipeline_options.generate_picture_images = True
        pipeline_options.allow_external_plugins = True

        self._converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options),
            }
        )

        os.makedirs(self.PREPROCESSOR_DIR_PATH, exist_ok=True)
    
    def __call__(self, pdf_path: Path) -> str:
        """
        Process a PDF document and return the path to the processed document.
        """
        cache_key = pdf_path.name
        cache_dir_path = self.PREPROCESSOR_DIR_PATH / f"{cache_key}.d"
        cache_content_path = cache_dir_path / "content.md"

        if cache_content_path.exists():
            return cache_content_path.read_text()

        processed_doc = self._converter.convert(pdf_path)
        
        os.makedirs(cache_dir_path, exist_ok=True)
        processed_doc.document.save_as_markdown(cache_content_path, artifacts_dir=cache_dir_path, image_mode=ImageRefMode.REFERENCED)
        return cache_content_path.read_text()
