from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = context.params
        max_size = params["MaxSize"]
        trace_file = params["TraceFile"]
        persistent = params["Persistent"]
        stop_trace = params["StopTrace"]

        if stop_trace:
            script = "netsh trace stop"

        else:
            script = f"netsh trace start capture=yes traceFile={trace_file}"

            if max_size != "":
                script += f" maxSize={max_size}"

            if persistent:
                script += " persistent=yes"

        return context.finish_inline(script)
