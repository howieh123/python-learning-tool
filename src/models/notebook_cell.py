from dataclasses import dataclass
from typing import List, Dict, Any, Optional

@dataclass
class NotebookCell:
    """A unit of the notebook interface where users can write and execute code."""
    id: str  # Unique identifier for the cell
    notebook_id: str  # Reference to the parent notebook
    cell_type: str  # Code/Markdown/Raw
    content: str  # The content of the cell (code or text)
    execution_count: int  # Number of times executed
    output: List[Dict[str, Any]]  # Results from the last execution
    metadata: Dict[str, Any]  # Additional information about the cell

    def __post_init__(self):
        if self.cell_type not in ["Code", "Markdown", "Raw"]:
            raise ValueError("cell_type must be 'Code', 'Markdown', or 'Raw'")
        if self.execution_count < 0:
            raise ValueError("execution_count must be non-negative")