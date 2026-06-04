import pyudev

class UsbFlashInfo:
    def __init__(self) -> None:

        self.usb_flash_serials = []

        context = pyudev.Context()

        for device in context.list_devices(subsystem="block"):

            # Відсікаємо партиції (наприклад, sda1, sda2) — нам потрібні цілі диски
            # У udev тип пристрою для цілого диска має значення 'disk'
            if device.get("DEVTYPE") == "disk":

                # Перевіряємо, чи підключено через USB
                if device.get("ID_BUS") == "usb":

                    dev_node = device.device_node
                    model = device.get("ID_MODEL", "Unknown Model")

                    # Витягуємо апаратний короткий номер
                    serial_short: object = device.get("ID_SERIAL_SHORT", "no serial number")

                    self.usb_flash_serials.append({"dev_node": dev_node, "model": model, "serial_short": serial_short})


    def __str__(self):
        result = ''

        result += f"{'Пристрій':<12} | {'Виробник/Модель':<30} | {'Серійний номер (як у Win)':<30}\n"
        result += "-" * 80
        result += "\n"

        for instance in self.usb_flash_serials:
            result += f"{instance['dev_node']:<12} | {instance['model']:<30} | {instance['serial_short']:<30}\n"

        if not self.usb_flash_serials:
            result += "USB-накопичувачів не знайдено. Перевірте, чи флешка підключена."

        return result



