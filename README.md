# ESPHome External Component: Signal Generator (AD9833 + MCP41010)

This repository provides an **ESPHome external component** for building a touchscreen‑controlled signal generator using:

- **AD9833** waveform generator (sine, triangle, square)
- **MCP41010** digital potentiometer (amplitude control)
- **ST7796 TFT display** with **XPT2046 touchscreen**

It supports:
- Real‑time frequency and gain sliders
- Waveform selection (Sine, Triangle, Square)
- Sweep modes (Linear, Logarithmic, Flat, Cycle)
- Preset sweeps (Audio, Fast Linear, Flat, FREQ0↔FREQ1 Cycle)
- Scope Mode with waveform preview and sweep visualization

---

## 📂 Directory Structure
my-signalgen-component/ 

	├──README.md                # Documentation
	├── esphome.yaml.example     # Example ESPHome config 
	└── components
		├── ad9833_component.h       # AD9833 driver 
		├── mcp41010_component.h     # MCP41010 driver 
		├── main.cpp                 # Component integration & sweep logic 

---

## 🚀 Usage

### 1. Reference in ESPHome YAML

```yaml
external_components:
  - source: github://<your-username>/my-signalgen-component

spi:
  clk_pin: GPIO18
  mosi_pin: GPIO23
  miso_pin: GPIO19

display:
  - platform: ili9xxx
    model: ST7796
    cs_pin: GPIO15
    dc_pin: GPIO2
    reset_pin: GPIO4
    rotation: 90
    id: st7796_display
    lambda: |-
      // UI drawing logic here
```
---
2. Example Project
See esphome.yaml.example for a full configuration including:
- Status bar
- Controls page
- Presets page
- Scope Mode with sliders, buttons, and sweep visualization
---
🛠 Hardware Connections

| Component | ESP32 Pin | Notes | 
| :--- | :---: | :--- |
| AD90833 CS | GPIO5 | Chip select | 
| MCP41010 CS | GPIO4 | Chip select | 
| ST7796 CS | GPIO15 | Display chip select | 
| ST7796 | GPIO2 | Data/command | 
| ST7796 | GPIO4 | Reset | 
| XPT2046 CS | GPIO14 | Touch chip select | 
| XPT2046 IRQ | GPIO27 | Touch interrupt | 
| SPI CLK | GPIO18 | Shared SPI clock | 
| SPI MOSI | GPIO23 | Shared SPI data out | 
| SPI MOSI | GPIO19 | Shared SPI data in | 
|||

---
🧪 Features to Test
- Frequency slider (20 Hz – 20 kHz)
- Gain slider (0–255)
- Waveform selector (Sine, Tri, Square)
- Sweep presets (Audio, Linear, Flat, Cycle)
- Scope Mode visualization
