# Hand-written, not generated: only the GimpUi 3.0 calls the plugin's dialog uses. Everything else on the dialog comes
# from Gtk 3 through the base class.
# The signatures are copied from pygobject-stubs' generator v2.20.0 output for GimpUi 3.0 (GIMP 3.2.2). When the plugin
# needs another GimpUi call, generate GimpUi with the generator (see tools/generate_gimp_stubs.sh) and copy the
# signature from its output.
from gi.repository import Gimp, GObject, Gtk

def init(prog_name: str) -> None: ...

class Dialog(Gtk.Dialog): ...

class ProcedureDialog(Dialog):
    def __init__(
        self,
        *,
        config: Gimp.ProcedureConfig | None = ...,
        procedure: Gimp.Procedure | None = ...,
        title: str = ...,
    ) -> None: ...
    @classmethod
    def new(
        cls, procedure: Gimp.Procedure, config: Gimp.ProcedureConfig, title: str | None = None
    ) -> ProcedureDialog: ...
    def fill(self, properties: list[str] | None = None) -> None: ...
    def run(self) -> bool: ...
    def set_sensitive(
        self,
        property: str,
        sensitive: bool,
        config: GObject.Object | None,
        config_property: str | None,
        config_invert: bool,
    ) -> None: ...
    def set_sensitive_if_in(
        self,
        property: str,
        config: GObject.Object | None,
        config_property: str,
        values: Gimp.ValueArray,
        in_values: bool,
    ) -> None: ...
