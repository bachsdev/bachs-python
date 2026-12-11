from __future__ import annotations

from .. import types as t
from .._decoders import decode_balance_settings
from .._params import NOT_GIVEN, NotGivenOr, body
from ._base import AsyncResource, Resource


class BalanceSettings(Resource):
    def get(self, *, timeout: float | None = None, max_retries: int | None = None) -> t.BalanceSettings:
        """Payout schedules and low balance alerts, keyed by currency. Needs a key with ``balance:read``."""
        return self._transport.request(
            "GET",
            "/v1/balance_settings",
            decode_balance_settings,
            timeout=timeout,
            max_retries=max_retries,
        )

    def update(
        self,
        *,
        schedule_by_currency: NotGivenOr[dict[str, t.PayoutScheduleInput]] = NOT_GIVEN,
        low_balance_alert_by_currency: NotGivenOr[dict[str, t.LowBalanceAlertInput | None]] = NOT_GIVEN,
        idempotency_key: str | None = None,
        timeout: float | None = None,
    ) -> t.BalanceSettings:
        """Change schedules and alerts by currency. A currency left out keeps its value; a schedule replaces that
        currency's schedule in full; ``None`` for a currency turns its alert off. Needs ``balance:write``."""
        return self._transport.request(
            "POST",
            "/v1/balance_settings",
            decode_balance_settings,
            body=body(
                schedule_by_currency=schedule_by_currency,
                low_balance_alert_by_currency=low_balance_alert_by_currency,
            ),
            has_body=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )


class AsyncBalanceSettings(AsyncResource):
    async def get(self, *, timeout: float | None = None, max_retries: int | None = None) -> t.BalanceSettings:
        """Payout schedules and low balance alerts, keyed by currency. Needs a key with ``balance:read``."""
        return await self._transport.request(
            "GET",
            "/v1/balance_settings",
            decode_balance_settings,
            timeout=timeout,
            max_retries=max_retries,
        )

    async def update(
        self,
        *,
        schedule_by_currency: NotGivenOr[dict[str, t.PayoutScheduleInput]] = NOT_GIVEN,
        low_balance_alert_by_currency: NotGivenOr[dict[str, t.LowBalanceAlertInput | None]] = NOT_GIVEN,
        idempotency_key: str | None = None,
        timeout: float | None = None,
    ) -> t.BalanceSettings:
        """Change schedules and alerts by currency. A currency left out keeps its value; a schedule replaces that
        currency's schedule in full; ``None`` for a currency turns its alert off. Needs ``balance:write``."""
        return await self._transport.request(
            "POST",
            "/v1/balance_settings",
            decode_balance_settings,
            body=body(
                schedule_by_currency=schedule_by_currency,
                low_balance_alert_by_currency=low_balance_alert_by_currency,
            ),
            has_body=True,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
