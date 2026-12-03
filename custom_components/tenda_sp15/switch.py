"""Switch platform for Tenda SP15."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchDeviceClass, SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CHANNELS, DOMAIN
from .coordinator import TendaSP15Coordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Tenda SP15 switches from a config entry."""
    coordinator: TendaSP15Coordinator = hass.data[DOMAIN][entry.entry_id]

    entities = [
        TendaSP15Switch(coordinator, entry.entry_id, dev_name, label)
        for dev_name, label in CHANNELS.items()
    ]
    async_add_entities(entities)


class TendaSP15Switch(CoordinatorEntity[TendaSP15Coordinator], SwitchEntity):
    """Representation of a single Tenda SP15 outlet or USB bank."""

    _attr_has_entity_name = True
    _attr_device_class = SwitchDeviceClass.OUTLET

    def __init__(
        self,
        coordinator: TendaSP15Coordinator,
        entry_id: str,
        dev_name: str,
        label: str,
    ) -> None:
        """Initialize the switch."""
        super().__init__(coordinator)
        self._dev_name = dev_name
        self._attr_name = label
        self._attr_unique_id = f"{coordinator.host}_{dev_name.lower()}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, coordinator.host)},
            name=coordinator.device_name,
            manufacturer="Tenda",
            model="Beli SP15",
        )

    @property
    def is_on(self) -> bool | None:
        """Return true if the outlet is on."""
        if self.coordinator.data is None:
            return None
        return self.coordinator.data.get(self._dev_name)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn the outlet on."""
        await self.coordinator.async_set_channel(self._dev_name, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn the outlet off."""
        await self.coordinator.async_set_channel(self._dev_name, False)
