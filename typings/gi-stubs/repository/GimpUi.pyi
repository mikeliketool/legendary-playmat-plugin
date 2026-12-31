# Hand-written: signatures copied from pygobject-stubs v2.20.0's GimpUi 3.0 output. Add more calls from there.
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
