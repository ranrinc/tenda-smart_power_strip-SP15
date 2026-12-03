"""Config flow for Tenda SP15 integration."""
from __future__ import annotations

from typing import Any

import aiohttp
import async_timeout
import voluptuous as vol

from homeassistant import config_entries
from homeassistant.const import CONF_HOST, CONF_NAME
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DEFAULT_PORT, DOMAIN


class TendaSP15ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Tenda SP15."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            name = user_input[CONF_NAME].strip()

            await self.async_set_unique_id(host)
            self._abort_if_unique_id_configured()

            session = async_get_clientsession(self.hass)
            try:
                async with async_timeout.timeout(5):
                    resp = await session.get(f"http://{host}:{DEFAULT_PORT}/getSta")
                    resp.raise_for_status()
                    data = await resp.json(content_type=None)

                if "sub_device" not in data.get("data", {}):
                    errors["base"] = "invalid_response"
                else:
                    return self.async_create_entry(
                        title=name,
                        data={CONF_HOST: host, CONF_NAME: name},
                    )
            except (aiohttp.ClientError, TimeoutError, ValueError):
                errors["base"] = "cannot_connect"

        schema = vol.Schema(
            {
                vol.Required(CONF_HOST): str,
                vol.Optional(CONF_NAME, default="Tenda SP15"): str,
            }
        )

        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)
