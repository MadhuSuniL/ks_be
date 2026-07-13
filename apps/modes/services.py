from apps.common.services import BaseService
from apps.modes.models import Mode, ModeResponse


class ModeService(BaseService):
    model = Mode


class ModeResponseService(BaseService):
    model = ModeResponse

    @classmethod
    def create(cls, **kwargs):
        # If version is already provided, use it
        if 'version' not in kwargs:
            topic = kwargs.get('topic')
            mode = kwargs.get('mode')
            last_version = cls.model.objects.filter(
                topic=topic,
                mode=mode,
            ).order_by('-version').first()
            if last_version:
                kwargs['version'] = last_version.version + 1
            else:
                kwargs['version'] = 1
        return super().create(**kwargs)
