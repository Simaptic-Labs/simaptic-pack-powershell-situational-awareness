from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.option_util import coerce_legacy_value


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        # Build the command as space-separated tokens. Invoke-WireTap tokenizes
        # -Command on spaces, so each switch/value must be its own token; joining
        # avoids gluing a bare switch onto the previous value option (e.g.
        # "record_audio 10" + "keylogger" -> "10keylogger", silently dropping the
        # switch). A leading/double space is also avoided regardless of order.
        parts = []
        for option, raw_value in params.items():
            values = coerce_legacy_value(raw_value)
            if option.lower() != "agent" and values and values != "":
                if isinstance(raw_value, bool):
                    # Native boolean -> [switch]: bare flag (no dash, per this
                    # module's command format) only when set, never "option False".
                    if raw_value:
                        parts.append(str(option))
                elif option.lower() == "time":
                    parts.append(str(values))
                else:
                    parts.append(str(option) + " " + str(values))

        script_end = 'Invoke-WireTap -Command "' + " ".join(parts) + '"'

        return context.finish(script_end)
