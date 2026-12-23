from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        instance = params["Instance"]
        check_all = params["CheckAll"]
        username = params["Username"]
        password = params["Password"]

        script = None
        if check_all:
            # Also load Get-SQLInstanceDomain to discover instances
            script = (
                context.load_script()
                + "\n"
                + context.load_script(
                    "situational_awareness/network/Get-SQLInstanceDomain.ps1"
                )
            )

            script_end = "Get-SQLInstanceDomain"
            if username != "":
                script_end += " -Username " + username
            if password != "":
                script_end += " -Password " + password
            script_end += " | Get-SQLServerLoginDefaultPw"

        elif instance != "":
            script_end = "Get-SQLServerLoginDefaultPw"
            script_end += " -Instance '" + instance + "'"

        else:
            raise ModuleValidationException(
                "Either CheckAll or Instance must be specified."
            )

        if script is not None:
            return context.finish_inline(script + script_end)
        return context.finish(script_end)
