from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        Passlist = params["Passlist"]
        # Verbose is a bool option but this module appends it as a literal value
        # (e.g. `-vbse False`); stringify to preserve the legacy output.
        Verbose = str(params["Verbose"])
        ServerType = params["ServerType"]
        Loginacc = params["Loginacc"]
        Loginpass = params["Loginpass"]

        script_end = " Fetch-Brute"
        if len(ServerType) >= 1:
            script_end += " -st " + ServerType
        script_end += " -pl " + Passlist
        if len(Verbose) >= 1:
            script_end += " -vbse " + Verbose
        if len(Loginacc) >= 1:
            script_end += " -lacc " + Loginacc
        if len(Loginpass) >= 1:
            script_end += " -lpass " + Loginpass

        return context.finish(script_end)
