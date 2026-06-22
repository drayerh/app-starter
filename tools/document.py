from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(description="Absolute or relative path to a PDF or DOCX file"),
) -> str:
    """Convert a PDF or DOCX file to markdown-formatted text given its file path.

    Reads the file at the given path and converts its contents to markdown using
    MarkItDown. Supports .pdf and .docx file types.

    When to use:
    - When you have a local file path to a document and need its content as markdown
    - When you do not already have the file's binary content in memory

    When not to use:
    - When you already have the binary content — use binary_document_to_markdown instead

    Examples:
    >>> document_path_to_markdown("/docs/report.pdf")
    '# Report Title\\n\\nContent...'
    >>> document_path_to_markdown("/docs/notes.docx")
    '# Notes\\n\\n- Item one...'
    """
    file_path = Path(path)
    file_type = file_path.suffix.lstrip(".")
    binary_data = file_path.read_bytes()
    return binary_document_to_markdown(binary_data, file_type)
