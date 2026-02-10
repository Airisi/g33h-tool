class CalibrationProfiles:
    """OT 校准参数模板（只读）"""
    FRE = 50
    IS_DC = 0

    # 最大量程
    CAL_MAX_U = 57.735
    CAL_MAX_I = 5.0

    # 按比例计算幅值
    def _scale(val: float, ratio: float) -> float:
        return round(val * ratio, 3)

    # ========= 量程校准 =========
    CAL_MAX = {
        "Ua": {"Mag": 57.735, "Ang":   0,  "Fre": 50, "IsDC": 0},
        "Ub": {"Mag": 57.735, "Ang": -120, "Fre": 50, "IsDC": 0},
        "Uc": {"Mag": 57.735, "Ang":  120, "Fre": 50, "IsDC": 0},
        "Ia": {"Mag": 5.0,    "Ang":   0,  "Fre": 50, "IsDC": 0},
        "Ib": {"Mag": 5.0,    "Ang": -120, "Fre": 50, "IsDC": 0},
        "Ic": {"Mag": 5.0,    "Ang":  120, "Fre": 50, "IsDC": 0},
    }

    CAL_MIN = {
        "Ua": {"Mag": 11.547, "Ang":   0,  "Fre": 50, "IsDC": 0},
        "Ub": {"Mag": 11.547, "Ang": -120, "Fre": 50, "IsDC": 0},
        "Uc": {"Mag": 11.547, "Ang":  120, "Fre": 50, "IsDC": 0},
        "Ia": {"Mag": 1.0,    "Ang":   0,  "Fre": 50, "IsDC": 0},
        "Ib": {"Mag": 1.0,    "Ang": -120, "Fre": 50, "IsDC": 0},
        "Ic": {"Mag": 1.0,    "Ang":  120, "Fre": 50, "IsDC": 0},
    }

    # ========= 相位校准 =========
    PHASE_POS1 = {
        "Ua": CAL_MAX["Ua"],
        "Ub": CAL_MIN["Ub"],
        "Uc": CAL_MIN["Uc"],
        "Ia": CAL_MIN["Ia"],
        "Ib": CAL_MIN["Ib"],
        "Ic": CAL_MIN["Ic"]
    }  # UA最大，其它最小

    PHASE_POS2 = {
        "Ua": CAL_MIN["Ua"],
        "Ub": CAL_MAX["Ub"],
        "Uc": CAL_MAX["Uc"],
        "Ia": CAL_MAX["Ia"],
        "Ib": CAL_MAX["Ib"],
        "Ic": CAL_MAX["Ic"]
    }  # UA最小，其它最大

    PHASE_POS3 = CAL_MAX               # UA参考，全部最大量程

    # 20% 最大量程
    TEST_20P = {
        "Ua": {"Mag": _scale(CAL_MAX_U, 0.2), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ub": {"Mag": _scale(CAL_MAX_U, 0.2), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Uc": {"Mag": _scale(CAL_MAX_U, 0.2), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
        "Ia": {"Mag": _scale(CAL_MAX_I, 0.2), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ib": {"Mag": _scale(CAL_MAX_I, 0.2), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Ic": {"Mag": _scale(CAL_MAX_I, 0.2), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
    }

    # 40% 最大量程
    TEST_40P = {
        "Ua": {"Mag": _scale(CAL_MAX_U, 0.4), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ub": {"Mag": _scale(CAL_MAX_U, 0.4), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Uc": {"Mag": _scale(CAL_MAX_U, 0.4), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
        "Ia": {"Mag": _scale(CAL_MAX_I, 0.4), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ib": {"Mag": _scale(CAL_MAX_I, 0.4), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Ic": {"Mag": _scale(CAL_MAX_I, 0.4), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
    }

    # 60% 最大量程
    TEST_60P = {
        "Ua": {"Mag": _scale(CAL_MAX_U, 0.6), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ub": {"Mag": _scale(CAL_MAX_U, 0.6), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Uc": {"Mag": _scale(CAL_MAX_U, 0.6), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
        "Ia": {"Mag": _scale(CAL_MAX_I, 0.6), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ib": {"Mag": _scale(CAL_MAX_I, 0.6), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Ic": {"Mag": _scale(CAL_MAX_I, 0.6), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
    }

    # 80% 最大量程
    TEST_80P = {
        "Ua": {"Mag": _scale(CAL_MAX_U, 0.8), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ub": {"Mag": _scale(CAL_MAX_U, 0.8), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Uc": {"Mag": _scale(CAL_MAX_U, 0.8), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
        "Ia": {"Mag": _scale(CAL_MAX_I, 0.8), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ib": {"Mag": _scale(CAL_MAX_I, 0.8), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Ic": {"Mag": _scale(CAL_MAX_I, 0.8), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
    }

    TEST_U_I_VARIED = {
        "Ua": {"Mag": _scale(CAL_MAX_U, 1.0), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ub": {"Mag": _scale(CAL_MAX_U, 0.6), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Uc": {"Mag": _scale(CAL_MAX_U, 0.2), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
        "Ia": {"Mag": _scale(CAL_MAX_I, 0.2), "Ang": 0,    "Fre": FRE, "IsDC": IS_DC},
        "Ib": {"Mag": _scale(CAL_MAX_I, 0.6), "Ang": -120, "Fre": FRE, "IsDC": IS_DC},
        "Ic": {"Mag": _scale(CAL_MAX_I, 1.0), "Ang": 120,  "Fre": FRE, "IsDC": IS_DC},
    }
