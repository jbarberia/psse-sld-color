def _get_psspy():
    import psse34
    import psspy

    return psspy


def _get_slider():
    import sliderPy

    return sliderPy


def initialize_psse():
    """Load the PSSE modules, initialize PSSE, and return its psspy module."""
    psspy = _get_psspy()
    ierr = psspy.psseinit()
    if ierr != 0:
        raise RuntimeError("PSSE initialization failed (ierr=%s)" % ierr)
    return psspy
