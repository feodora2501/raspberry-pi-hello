from shell_command import get_device_ip
from tg_api import mass_message

ip = get_device_ip()

mass_message(ip)
