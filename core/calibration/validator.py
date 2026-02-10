# core/calibration/validator.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Tuple


@dataclass
class ValueCheckResult:
    """
    单值校验结果

    - ok: 是否通过
    - ref: 参考值
    - actual: 实际值
    - err_abs: 绝对误差（actual - ref）
    - err_ratio: 相对误差（(actual-ref)/ref），ref=0 时为 None
    """
    ok: bool
    ref: float
    actual: float
    err_abs: float
    err_ratio: Optional[float]


@dataclass
class ChannelCheckResult:
    """
    单通道校验结果（幅值+相位）

    - mag: 幅值校验结果
    - ang: 相位校验结果
    - ok: mag 和 ang 都通过才为 True
    """
    mag: ValueCheckResult
    ang: ValueCheckResult
    ok: bool


class CalibrationValidator:
    """
    校准/测量校验器

    说明：
    - 本模块不依赖 UI，不操作任何控件
    - 仅做误差计算与是否通过的判定
    """

    @staticmethod
    def _safe_float(v, default: float = 0.0) -> float:
        try:
            return float(v)
        except Exception:
            return default

    @staticmethod
    def check_ratio(
            actual: float,
            ref: float,
            tol_ratio: float,
    ) -> ValueCheckResult:
        """
        按比例容差校验（用于幅值）

        :param actual: 实际值
        :param ref: 参考值
        :param tol_ratio: 比例容差，例如 0.2 表示 ±20%
        """
        actual = CalibrationValidator._safe_float(actual)
        ref = CalibrationValidator._safe_float(ref)

        err_abs = actual - ref

        if ref == 0.0:
            # ref=0 时无法计算相对误差，只能认为：
            # - actual 也为 0 则 ok
            # - 否则 fail
            ok = (actual == 0.0)
            return ValueCheckResult(
                ok=ok,
                ref=ref,
                actual=actual,
                err_abs=err_abs,
                err_ratio=None,
            )

        err_ratio = err_abs / ref
        ok = abs(err_ratio) <= tol_ratio

        return ValueCheckResult(
            ok=ok,
            ref=ref,
            actual=actual,
            err_abs=err_abs,
            err_ratio=err_ratio,
        )

    @staticmethod
    def _wrap_phase_deg(delta_deg: float) -> float:
        """
        把相位差归一到 [-180, 180]，避免 179° vs -179° 这种误判。
        """
        d = float(delta_deg)
        while d > 180.0:
            d -= 360.0
        while d < -180.0:
            d += 360.0
        return d

    @staticmethod
    def check_phase_deg(
            actual_deg: float,
            ref_deg: float,
            abs_tol_deg: float,
    ) -> ValueCheckResult:
        """
        相位绝对容差校验（单位 deg）

        :param actual_deg: 实际相位
        :param ref_deg: 参考相位
        :param abs_tol_deg: 绝对容差（deg）
        """
        actual_deg = CalibrationValidator._safe_float(actual_deg)
        ref_deg = CalibrationValidator._safe_float(ref_deg)

        delta = CalibrationValidator._wrap_phase_deg(actual_deg - ref_deg)
        ok = abs(delta) <= abs_tol_deg

        # 相位的 err_ratio 没意义，置 None
        return ValueCheckResult(
            ok=ok,
            ref=ref_deg,
            actual=actual_deg,
            err_abs=delta,
            err_ratio=None,
        )

    @staticmethod
    def check_channel(
            actual_mag: float,
            ref_mag: float,
            actual_ang_deg: float,
            ref_ang_deg: float,
            tol_mag_ratio: float,
            abs_tol_phase_deg: float,
    ) -> ChannelCheckResult:
        """
        单通道校验（mag + ang）
        """
        mag_r = CalibrationValidator.check_ratio(
            actual=actual_mag,
            ref=ref_mag,
            tol_ratio=tol_mag_ratio,
        )
        ang_r = CalibrationValidator.check_phase_deg(
            actual_deg=actual_ang_deg,
            ref_deg=ref_ang_deg,
            abs_tol_deg=abs_tol_phase_deg,
        )
        return ChannelCheckResult(
            mag=mag_r,
            ang=ang_r,
            ok=(mag_r.ok and ang_r.ok),
        )

    @staticmethod
    def validate_three_phase(
            actual: Dict[str, Dict[str, float]],
            ref: Dict[str, Dict[str, float]],
            tol_mag_ratio: float = 0.20,
            abs_tol_phase_deg: float = 2.0,
            channels: Tuple[str, ...] = ("Ua", "Ub", "Uc", "Ia", "Ib", "Ic"),
    ) -> Dict[str, object]:
        """
        三相幅值/相位校验

        数据格式约定：
        actual/ref:
        {
            "Ua": {"mag": 57.735, "ang": 0.0},
            "Ub": {"mag": 57.735, "ang": -120.0},
            ...
        }

        返回：
        {
            "__all_ok__": bool,
            "Ua": ChannelCheckResult,
            ...
        }
        """
        result: Dict[str, object] = {}
        all_ok = True

        for ch in channels:
            a = actual.get(ch, {})
            r = ref.get(ch, {})

            ch_r = CalibrationValidator.check_channel(
                actual_mag=CalibrationValidator._safe_float(a.get("mag", 0.0)),
                ref_mag=CalibrationValidator._safe_float(r.get("mag", 0.0)),
                actual_ang_deg=CalibrationValidator._safe_float(a.get("ang", 0.0)),
                ref_ang_deg=CalibrationValidator._safe_float(r.get("ang", 0.0)),
                tol_mag_ratio=tol_mag_ratio,
                abs_tol_phase_deg=abs_tol_phase_deg,
            )

            result[ch] = ch_r
            if not ch_r.ok:
                all_ok = False

        result["__all_ok__"] = all_ok
        return result

    @staticmethod
    def select_cal_type(
            cal_result: Dict[str, object],
            cal_type: str,
    ) -> Dict[str, object]:
        """
        可选：用于兼容你 check_ai_calibration 的 cal_type 逻辑。
        如果你 AI 校准结果区分 min/max，可以在这里做筛选。

        目前默认直接返回，不做任何处理。
        """
        _ = cal_type
        return cal_result
