from apps.common.services import BaseService
from apps.topics.models import Topic


class TopicService(BaseService):
    model = Topic
