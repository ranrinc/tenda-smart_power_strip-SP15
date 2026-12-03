# Tenda SP15 Smart Power Strip for Home Assistant

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)
[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ranrinc&repository=tenda-smart_power_strip-SP15&category=integration)

A local-polling Home Assistant integration for the **Tenda Beli SP15** smart Wi-Fi power strip. It communicates directly over your local network via the SP15's HTTP API (`port 5000`) using a single `DataUpdateCoordinator` request every 10 seconds to control all 3 AC sockets and the USB bank without cloud dependencies.

## Features

- **100% Local Control:** Communicates directly with the SP15 over LAN (`http://<IP>:5000`). No cloud required after initial Wi-Fi pairing.
- **Efficient Single-Poll Architecture:** Polls `/getSta` once every 10 seconds to update all 4 entities simultaneously, preventing device timeouts.
- **UI Configuration:** Easy setup via **Settings > Devices & Services > Add Integration**.
- **Grouped Device Entities:** Creates a single **Tenda SP15** device with 4 switch entities:
  - Socket 1 (`PLUG1`)
  - Socket 2 (`PLUG2`)
  - Socket 3 (`PLUG3`)
  - USB Ports (`USB`)

## Prerequisites

1. Pair your Tenda SP15 to your 2.4 GHz Wi-Fi network using the **Tenda Beli** mobile app.
2. Assign a **static IP / DHCP reservation** to the SP15 on your router so its local IP address does not change.

## Installation

### Option 1: Home Assistant Marketplace / HACS (Recommended)

1. Click the **My Home Assistant** badge above, or open **HACS / Marketplace > Custom repositories** in Home Assistant.
2. Add the repository URL `https://github.com/ranrinc/tenda-smart_power_strip-SP15` with category **Integration**.
3. Click **Download** and restart Home Assistant.

### Option 2: Manual Installation

1. Download the latest release ZIP and extract it.
2. Copy the `custom_components/tenda_sp15` folder into your Home Assistant `/config/custom_components/` directory.
3. Restart Home Assistant.

## Configuration

1. In Home Assistant, go to **Settings > Devices & Services**.
2. Click **+ Add Integration** and search for **Tenda SP15**.
3. Enter the reserved **IP Address** of your power strip and an optional **Device Name**.
4. Click **Submit**.