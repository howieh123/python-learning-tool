from typing import List, Optional
from src.models.notebook_cell import NotebookCell

class NotebookService:
    """Service for managing notebook cells."""
    
    def __init__(self):
        self.cells = {}  # In-memory storage for notebook cells
    
    def create_cell(self, cell: NotebookCell) -> NotebookCell:
        """Create a new notebook cell."""
        self.cells[cell.id] = cell
        return cell
    
    def get_cell(self, cell_id: str) -> Optional[NotebookCell]:
        """Retrieve a notebook cell by ID."""
        return self.cells.get(cell_id)
    
    def update_cell(self, cell_id: str, updated_cell: NotebookCell) -> Optional[NotebookCell]:
        """Update an existing notebook cell."""
        if cell_id in self.cells:
            self.cells[cell_id] = updated_cell
            return updated_cell
        return None
    
    def delete_cell(self, cell_id: str) -> bool:
        """Delete a notebook cell by ID."""
        if cell_id in self.cells:
            del self.cells[cell_id]
            return True
        return False
    
    def list_cells(self) -> List[NotebookCell]:
        """List all notebook cells."""
        return list(self.cells.values())
    
    def get_cells_by_notebook(self, notebook_id: str) -> List[NotebookCell]:
        """Get cells for a specific notebook."""
        return [cell for cell in self.cells.values() if cell.notebook_id == notebook_id]