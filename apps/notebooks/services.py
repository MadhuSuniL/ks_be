from apps.common.services import BaseService
from apps.notebooks.models import Notebook


class NotebookService(BaseService):
    model = Notebook
