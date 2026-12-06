from typing import Any

from allauth.account.adapter import DefaultAccountAdapter

from .tasks import send_async_email


class CustomAccountAdapter(DefaultAccountAdapter):  # type: ignore[misc]
    def send_mail(
        self, template_prefix: str, email: str, context: dict[str, Any]
    ) -> None:
        context.update(
            {
                "current_site": {
                    "domain": "https://qwsl.click",
                    "name": "QWShortLink",
                },
            }
        )

        msg = self.render_mail(template_prefix, email, context)

        send_async_email.delay(
            subject=msg.subject,
            message=msg.body,
            sender=msg.from_email,
            recipient=msg.to[0] if msg.to else "",
        )
