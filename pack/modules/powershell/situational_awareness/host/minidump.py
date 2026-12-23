from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        script_end = ""
        for option, values in params.items():
            if option.lower() != "agent" and values and values != "":
                if option == "ProcessName":
                    script_end = "Get-Process " + values + " | Out-Minidump"
                elif option == "ProcessId":
                    script_end = "Get-Process -Id " + values + " | Out-Minidump"

        for option, values in params.items():
            if (
                values
                and values != ""
                and (option not in ("Agent", "ProcessName", "ProcessId"))
            ):
                script_end += " -" + str(option) + " " + str(values)

        return context.finish(script_end)
