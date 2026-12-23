# tasmota-de

German (`de_DE`) builds of [Tasmota](https://github.com/arendst/Tasmota) variants that have no official German release.

This is an unofficial project and not affiliated with the Tasmota team. New Tasmota releases are built automatically from the unmodified source; only the language and the default OTA URL differ.

If you need the standard variants, use the official `tasmota-DE` and `tasmota32-DE` builds from the [Tasmota releases](https://github.com/arendst/Tasmota/releases/latest).

## Available builds

| Variant | Chip | OTA URL |
|---|---|---|
| `tasmota-ir-DE` | ESP8266 | `http://tasmota.tradespite.workers.dev/tasmota-ir-DE.bin.gz` |
| `tasmota32c3-DE` | ESP32-C3 | `http://tasmota.tradespite.workers.dev/tasmota32c3-DE.bin` |

The OTA URLs use HTTP because ESP8266 devices cannot use HTTPS for updates.

All files and their checksums (`SHA256SUMS`) are on the [releases page](https://github.com/tradespite/tasmota-de/releases/latest).

## Update over the air

Your settings are kept when you switch from the English build of the same variant. Create a backup first anyway: **Configuration → Backup Configuration**.

1. Open **Tools → Console** on the device.
2. Set the OTA URL of your variant from the table above:

   ```
   OtaUrl http://tasmota.tradespite.workers.dev/tasmota-ir-DE.bin.gz
   ```

3. Start the update:

   ```
   Upgrade 1
   ```

The device stores the URL, so later updates only need step 3 or a click on **Firmware Upgrade → Start upgrade**. Updates are never installed automatically.

If the device already runs a build from this project, `OtaUrl 1` restores the correct URL.

## Update by file upload

Download the files from the [releases page](https://github.com/tradespite/tasmota-de/releases/latest) and open **Firmware Upgrade → Upgrade by file upload**.

- **ESP32-C3:** upload `tasmota32c3-DE.bin`.
- **ESP8266:** upload `tasmota-ir-minimal.bin.gz` first, wait for the restart, then upload `tasmota-ir-DE.bin.gz`. Devices with 1 MB flash cannot hold the old and the new firmware at the same time.

`tasmota32c3-DE.factory.bin` is only for the first installation over a serial connection.

## License

[GPL-3.0](LICENSE), the same license as Tasmota. Each release links to the exact Tasmota source and the build configuration it was made from.

## Disclaimer

The firmware comes without any warranty; use it at your own risk. Never open or connect a device over serial while it is plugged into mains power.

Please report bugs to the Tasmota project only if they also occur with an official build. For problems with the German builds, [open an issue here](https://github.com/tradespite/tasmota-de/issues).
