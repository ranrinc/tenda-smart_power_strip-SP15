"""DataUpdateCoordinator for Tenda SP15."""
from __future__ import annotations

import asyncio
from datetime import timedelta
import logging
from typing import Any

import aiohttp

from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DEFAULT_PORT, DOMAIN, SCAN_INTERVAL_SECONDS

_LOGGER = logging.getLogger(__name__)


class TendaSP15Coordinator(DataUpdateCoordinator[dict[str, bool]]):
    """Coordinator to manage polling and commands for Tenda SP15."""

    def __init__(self, hass: HomeAssistant, host: str, name: str) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=f"{DOMAIN}_{host}",
            update_interval=timedelta(seconds=SCAN_INTERVAL_SECONDS),
        )
        self.host = host
        self.device_name = name
        self.base_url = f"http://{host}:{DEFAULT_PORT}"
        self.session = async_get_clientsession(hass)

    async def _async_update_data(self) -> dict[str, bool]:
        """Fetch state of all sub-devices from /getSta."""
        try:
            async with asyncio.timeout(5):
                response = await self.session.get(f"{self.base_url}/getSta")
                response.raise_for_status()
                payload = await response.json(content_type=None)

            sub_devices = payload.get("data", {}).get("sub_device", [])
            if not sub_devices:
                raise UpdateFailed("Empty sub_device array returned from Tenda SP15")

            states: dict[str, bool] = {}
            for item in sub_devices:
                dev_name = item.get("dev_name")
                if dev_name:
                    states[dev_name] = item.get("status") == 1

            return states

        except (aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise UpdateFailed(f"Error communicating with Tenda SP15 at {self.host}: {err}") from err

    async def async_set_channel(self, dev_name: str, turn_on: bool) -> None:
        """Send command to toggle a specific channel via /setSta."""
        body: dict[str, Any] = {
            "sub_device": [
                {
                    "dev_name": dev_name,
                    "action": 1 if turn_on else 0,
                }
            ]
        }
        try:
            async with asyncio.timeout(5):
                response = await self.session.post(
                    f"{self.base_url}/setSta",
                    json=body,
                    headers={"Content-Type": "application/json"},
                )
                response.raise_for_status()

            if self.data is not None:
                self.data[dev_name] = turn_on
                self.async_set_updated_data(self.data)
            await self.async_request_refresh()

        except (aiohttp.ClientError, TimeoutError) as err:
            raise HomeAssistantError(
                f"Failed to set {dev_name} on Tenda SP15 at {self.host}: {err}"
            ) from err
