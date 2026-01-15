class CalibrationService:
    def __init__(self, ssh_service):
        self.ssh = ssh_service

    def run(self):
        steps = [
            "cd /opt/calibration",
            "./init_board.sh",
            "./calibrate_adc.sh",
            "./calibrate_dac.sh",
            "./save_result.sh"
        ]

        results = []

        for cmd in steps:
            out, err = self.ssh.execute(cmd)
            if err:
                raise RuntimeError(f"命令失败: {cmd}\n{err}")
            results.append(out)

        return results
