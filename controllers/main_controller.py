from services.ssh_service import SSHService
from services.calibration_service import CalibrationService

class MainController:
    def __init__(self, view):
        self.view = view

    def start_calibration(self, device_info):
        ssh = SSHService(**device_info)
        ssh.connect()

        calibration = CalibrationService(ssh)
        results = calibration.run()

        ssh.close()
        return results
