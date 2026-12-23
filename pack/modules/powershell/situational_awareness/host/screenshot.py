from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.option_util import coerce_legacy_value


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        # The output extension is read from the registered module after
        # generation; context.module is a copy, so set it there.
        module = context.main_menu.modulesv2.modules[context.module.id]
        params = dict(context.params)
        if params["Ratio"]:
            if params["Ratio"] != "0":
                module.output_extension = "jpg"
            else:
                params["Ratio"] = ""
                module.output_extension = "png"
        else:
            module.output_extension = "png"

        script_end = "\nGet-Screenshot"
        for option, raw_value in params.items():
            values = coerce_legacy_value(raw_value)
            if option.lower() != "agent" and values and values != "":
                if values.lower() == "true":
                    # if we're just adding a switch
                    script_end += " -" + str(option)
                else:
                    script_end += " -" + str(option) + " " + str(values)

        return context.finish(script_end)
