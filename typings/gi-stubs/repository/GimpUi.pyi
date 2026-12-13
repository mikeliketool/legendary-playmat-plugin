from typing import Final
import cairo
from gi.repository import Gtk
from gi.repository import Gegl
from gi.repository import Gimp
from gi.repository import GdkPixbuf
from typing import Any
from collections.abc import Callable
from typing_extensions import Unpack
from gi.repository import Gdk
from gi.repository import Gio
from gi.repository import GObject
from gi.repository import GLib
from gi.repository import Babl
from typing import type_check_only
from gi import _gi
from gi.repository import Pango
from typing_extensions import Never
from collections.abc import Sequence
from typing import TypeAlias
from typing import Literal
from enum import IntEnum
from typing_extensions import TypeVar
from typing_extensions import TypeVarTuple
_SomeSurface = TypeVar("_SomeSurface", bound=cairo.Surface)
_DataTs = TypeVarTuple("_DataTs", default=Unpack[tuple[()]])



COLOR_SELECTOR_BAR_SIZE: Final[int]
COLOR_SELECTOR_SIZE: Final[int]
ICON_APPLICATION_EXIT: Final = 'application-exit'
ICON_ASPECT_LANDSCAPE: Final = 'gimp-landscape'
ICON_ASPECT_PORTRAIT: Final = 'gimp-portrait'
ICON_ATTACH: Final = 'gimp-attach'
ICON_BUSINESS_CARD: Final = 'gimp-business-card'
ICON_CAP_BUTT: Final = 'gimp-cap-butt'
ICON_CAP_ROUND: Final = 'gimp-cap-round'
ICON_CAP_SQUARE: Final = 'gimp-cap-square'
ICON_CENTER: Final = 'gimp-center'
ICON_CENTER_HORIZONTAL: Final = 'gimp-hcenter'
ICON_CENTER_VERTICAL: Final = 'gimp-vcenter'
ICON_CHAIN_HORIZONTAL: Final = 'gimp-hchain'
ICON_CHAIN_HORIZONTAL_BROKEN: Final = 'gimp-hchain-broken'
ICON_CHAIN_VERTICAL: Final = 'gimp-vchain'
ICON_CHAIN_VERTICAL_BROKEN: Final = 'gimp-vchain-broken'
ICON_CHANNEL: Final = 'gimp-channel'
ICON_CHANNEL_ALPHA: Final = 'gimp-channel-alpha'
ICON_CHANNEL_BLUE: Final = 'gimp-channel-blue'
ICON_CHANNEL_GRAY: Final = 'gimp-channel-gray'
ICON_CHANNEL_GREEN: Final = 'gimp-channel-green'
ICON_CHANNEL_INDEXED: Final = 'gimp-channel-indexed'
ICON_CHANNEL_RED: Final = 'gimp-channel-red'
ICON_CHAR_PICKER: Final = 'gimp-char-picker'
ICON_CLOSE: Final = 'gimp-close'
ICON_CLOSE_ALL: Final = 'gimp-close-all'
ICON_COLORMAP: Final = 'gimp-colormap'
ICON_COLORS_DEFAULT: Final = 'gimp-default-colors'
ICON_COLORS_SWAP: Final = 'gimp-swap-colors'
ICON_COLOR_PICKER_BLACK: Final = 'gimp-color-picker-black'
ICON_COLOR_PICKER_GRAY: Final = 'gimp-color-picker-gray'
ICON_COLOR_PICKER_WHITE: Final = 'gimp-color-picker-white'
ICON_COLOR_PICK_FROM_SCREEN: Final = 'gimp-color-pick-from-screen'
ICON_COLOR_SELECTOR_CMYK: Final = 'gimp-color-cmyk'
ICON_COLOR_SELECTOR_TRIANGLE: Final = 'gimp-color-triangle'
ICON_COLOR_SELECTOR_WATER: Final = 'gimp-color-water'
ICON_COLOR_SPACE_LINEAR: Final = 'gimp-color-space-linear'
ICON_COLOR_SPACE_NON_LINEAR: Final = 'gimp-color-space-non-linear'
ICON_COLOR_SPACE_PERCEPTUAL: Final = 'gimp-color-space-perceptual'
ICON_CONTROLLER: Final = 'gimp-controller'
ICON_CONTROLLER_KEYBOARD: Final = 'gimp-controller-keyboard'
ICON_CONTROLLER_LINUX_INPUT: Final = 'gimp-controller-linux-input'
ICON_CONTROLLER_MIDI: Final = 'gimp-controller-midi'
ICON_CONTROLLER_WHEEL: Final = 'gimp-controller-wheel'
ICON_CONVERT_GRAYSCALE: Final = 'gimp-convert-grayscale'
ICON_CONVERT_INDEXED: Final = 'gimp-convert-indexed'
ICON_CONVERT_RGB: Final = 'gimp-convert-rgb'
ICON_CURSOR: Final = 'gimp-cursor'
ICON_CURVE_FREE: Final = 'gimp-curve-free'
ICON_CURVE_SMOOTH: Final = 'gimp-curve-smooth'
ICON_DETACH: Final = 'gimp-detach'
ICON_DIALOG_CHANNELS: Final = 'gimp-channels'
ICON_DIALOG_DASHBOARD: Final = 'gimp-dashboard'
ICON_DIALOG_DEVICE_STATUS: Final = 'gimp-device-status'
ICON_DIALOG_ERROR: Final = 'dialog-error'
ICON_DIALOG_IMAGES: Final = 'gimp-images'
ICON_DIALOG_INFORMATION: Final = 'dialog-information'
ICON_DIALOG_LAYERS: Final = 'gimp-layers'
ICON_DIALOG_NAVIGATION: Final = 'gimp-navigation'
ICON_DIALOG_PATHS: Final = 'gimp-paths'
ICON_DIALOG_QUESTION: Final = 'dialog-question'
ICON_DIALOG_RESHOW_FILTER: Final = 'gimp-reshow-filter'
ICON_DIALOG_TOOLS: Final = 'gimp-tools'
ICON_DIALOG_TOOL_OPTIONS: Final = 'gimp-tool-options'
ICON_DIALOG_UNDO_HISTORY: Final = 'gimp-undo-history'
ICON_DIALOG_WARNING: Final = 'dialog-warning'
ICON_DISPLAY: Final = 'gimp-display'
ICON_DISPLAY_FILTER: Final = 'gimp-display-filter'
ICON_DISPLAY_FILTER_CLIP_WARNING: Final = 'gimp-display-filter-clip-warning'
ICON_DISPLAY_FILTER_COLORBLIND: Final = 'gimp-display-filter-colorblind'
ICON_DISPLAY_FILTER_CONTRAST: Final = 'gimp-display-filter-contrast'
ICON_DISPLAY_FILTER_GAMMA: Final = 'gimp-display-filter-gamma'
ICON_DISPLAY_FILTER_LCMS: Final = 'gimp-display-filter-lcms'
ICON_DISPLAY_FILTER_PROOF: Final = 'gimp-display-filter-proof'
ICON_DOCUMENT_NEW: Final = 'document-new'
ICON_DOCUMENT_OPEN: Final = 'document-open'
ICON_DOCUMENT_OPEN_RECENT: Final = 'document-open-recent'
ICON_DOCUMENT_PAGE_SETUP: Final = 'document-page-setup'
ICON_DOCUMENT_PRINT: Final = 'document-print'
ICON_DOCUMENT_PRINT_RESOLUTION: Final = 'document-print'
ICON_DOCUMENT_PROPERTIES: Final = 'document-properties'
ICON_DOCUMENT_REVERT: Final = 'document-revert'
ICON_DOCUMENT_SAVE: Final = 'document-save'
ICON_DOCUMENT_SAVE_AS: Final = 'document-save-as'
ICON_DYNAMICS: Final = 'gimp-dynamics'
ICON_EDIT: Final = 'gtk-edit'
ICON_EDIT_CLEAR: Final = 'edit-clear'
ICON_EDIT_COPY: Final = 'edit-copy'
ICON_EDIT_CUT: Final = 'edit-cut'
ICON_EDIT_DELETE: Final = 'edit-delete'
ICON_EDIT_FIND: Final = 'edit-find'
ICON_EDIT_PASTE: Final = 'edit-paste'
ICON_EDIT_PASTE_AS_NEW: Final = 'gimp-paste-as-new'
ICON_EDIT_PASTE_INTO: Final = 'gimp-paste-into'
ICON_EDIT_REDO: Final = 'edit-redo'
ICON_EDIT_UNDO: Final = 'edit-undo'
ICON_EFFECT: Final = 'gimp-effects'
ICON_EVEN_HORIZONTAL_GAP: Final = 'gimp-even-horizontal-gap'
ICON_EVEN_VERTICAL_GAP: Final = 'gimp-even-vertical-gap'
ICON_FILE_MANAGER: Final = 'gimp-file-manager'
ICON_FILL_HORIZONTAL: Final = 'gimp-hfill'
ICON_FILL_VERTICAL: Final = 'gimp-vfill'
ICON_FOLDER_NEW: Final = 'folder-new'
ICON_FONT: Final = 'gtk-select-font'
ICON_FORMAT_INDENT_LESS: Final = 'format-indent-less'
ICON_FORMAT_INDENT_MORE: Final = 'format-indent-more'
ICON_FORMAT_JUSTIFY_CENTER: Final = 'format-justify-center'
ICON_FORMAT_JUSTIFY_FILL: Final = 'format-justify-fill'
ICON_FORMAT_JUSTIFY_LEFT: Final = 'format-justify-left'
ICON_FORMAT_JUSTIFY_RIGHT: Final = 'format-justify-right'
ICON_FORMAT_TEXT_BOLD: Final = 'format-text-bold'
ICON_FORMAT_TEXT_DIRECTION_LTR: Final = 'format-text-direction-ltr'
ICON_FORMAT_TEXT_DIRECTION_RTL: Final = 'format-text-direction-rtl'
ICON_FORMAT_TEXT_DIRECTION_TTB_LTR: Final = 'gimp-text-dir-ttb-ltr'
ICON_FORMAT_TEXT_DIRECTION_TTB_LTR_UPRIGHT: Final = 'gimp-text-dir-ttb-ltr-upright'
ICON_FORMAT_TEXT_DIRECTION_TTB_RTL: Final = 'gimp-text-dir-ttb-rtl'
ICON_FORMAT_TEXT_DIRECTION_TTB_RTL_UPRIGHT: Final = 'gimp-text-dir-ttb-rtl-upright'
ICON_FORMAT_TEXT_ITALIC: Final = 'format-text-italic'
ICON_FORMAT_TEXT_SPACING_LETTER: Final = 'gimp-letter-spacing'
ICON_FORMAT_TEXT_SPACING_LINE: Final = 'gimp-line-spacing'
ICON_FORMAT_TEXT_STRIKETHROUGH: Final = 'format-text-strikethrough'
ICON_FORMAT_TEXT_UNDERLINE: Final = 'format-text-underline'
ICON_FRAME: Final = 'gimp-frame'
ICON_GEGL: Final = 'gimp-gegl'
ICON_GO_BOTTOM: Final = 'go-bottom'
ICON_GO_DOWN: Final = 'go-down'
ICON_GO_FIRST: Final = 'go-first'
ICON_GO_HOME: Final = 'go-home'
ICON_GO_LAST: Final = 'go-last'
ICON_GO_NEXT: Final = 'go-next'
ICON_GO_PREVIOUS: Final = 'go-previous'
ICON_GO_TOP: Final = 'go-top'
ICON_GO_UP: Final = 'go-up'
ICON_GRADIENT_BILINEAR: Final = 'gimp-gradient-bilinear'
ICON_GRADIENT_CONICAL_ASYMMETRIC: Final = 'gimp-gradient-conical-asymmetric'
ICON_GRADIENT_CONICAL_SYMMETRIC: Final = 'gimp-gradient-conical-symmetric'
ICON_GRADIENT_LINEAR: Final = 'gimp-gradient-linear'
ICON_GRADIENT_RADIAL: Final = 'gimp-gradient-radial'
ICON_GRADIENT_SHAPEBURST_ANGULAR: Final = 'gimp-gradient-shapeburst-angular'
ICON_GRADIENT_SHAPEBURST_DIMPLED: Final = 'gimp-gradient-shapeburst-dimpled'
ICON_GRADIENT_SHAPEBURST_SPHERICAL: Final = 'gimp-gradient-shapeburst-spherical'
ICON_GRADIENT_SPIRAL_ANTICLOCKWISE: Final = 'gimp-gradient-spiral-anticlockwise'
ICON_GRADIENT_SPIRAL_CLOCKWISE: Final = 'gimp-gradient-spiral-clockwise'
ICON_GRADIENT_SQUARE: Final = 'gimp-gradient-square'
ICON_GRAVITY_EAST: Final = 'gimp-gravity-east'
ICON_GRAVITY_NORTH: Final = 'gimp-gravity-north'
ICON_GRAVITY_NORTH_EAST: Final = 'gimp-gravity-north-east'
ICON_GRAVITY_NORTH_WEST: Final = 'gimp-gravity-north-west'
ICON_GRAVITY_SOUTH: Final = 'gimp-gravity-south'
ICON_GRAVITY_SOUTH_EAST: Final = 'gimp-gravity-south-east'
ICON_GRAVITY_SOUTH_WEST: Final = 'gimp-gravity-south-west'
ICON_GRAVITY_WEST: Final = 'gimp-gravity-west'
ICON_GRID: Final = 'gimp-grid'
ICON_HELP: Final = 'system-help'
ICON_HELP_ABOUT: Final = 'help-about'
ICON_HELP_USER_MANUAL: Final = 'gimp-user-manual'
ICON_HISTOGRAM: Final = 'gimp-histogram'
ICON_HISTOGRAM_LINEAR: Final = 'gimp-histogram-linear'
ICON_HISTOGRAM_LOGARITHMIC: Final = 'gimp-histogram-logarithmic'
ICON_IMAGE: Final = 'gimp-image'
ICON_IMAGE_OPEN: Final = 'gimp-image-open'
ICON_IMAGE_RELOAD: Final = 'gimp-image-reload'
ICON_INPUT_DEVICE: Final = 'gimp-input-device'
ICON_INVERT: Final = 'gimp-invert'
ICON_JOIN_BEVEL: Final = 'gimp-join-bevel'
ICON_JOIN_MITER: Final = 'gimp-join-miter'
ICON_JOIN_ROUND: Final = 'gimp-join-round'
ICON_LAYER: Final = 'gimp-layer'
ICON_LAYER_ANCHOR: Final = 'gimp-anchor'
ICON_LAYER_FLOATING_SELECTION: Final = 'gimp-floating-selection'
ICON_LAYER_LINK_LAYER: Final = 'emblem-symbolic-link'
ICON_LAYER_MASK: Final = 'gimp-layer-mask'
ICON_LAYER_MERGE_DOWN: Final = 'gimp-merge-down'
ICON_LAYER_TEXT_LAYER: Final = 'gimp-text-layer'
ICON_LAYER_TO_IMAGESIZE: Final = 'gimp-layer-to-imagesize'
ICON_LAYER_VECTOR_LAYER: Final = 'gimp-tool-path'
ICON_LINKED: Final = 'gimp-linked'
ICON_LIST: Final = 'gimp-list'
ICON_LIST_ADD: Final = 'list-add'
ICON_LIST_REMOVE: Final = 'list-remove'
ICON_LOCK: Final = 'gimp-lock'
ICON_LOCK_ALPHA: Final = 'gimp-lock-alpha'
ICON_LOCK_CONTENT: Final = 'gimp-lock-content'
ICON_LOCK_MULTI: Final = 'gimp-lock-multi'
ICON_LOCK_PATH: Final = 'gimp-lock-path'
ICON_LOCK_POSITION: Final = 'gimp-lock-position'
ICON_LOCK_VISIBILITY: Final = 'gimp-lock-visibility'
ICON_MARKER: Final = 'gimp-marker'
ICON_MENU_LEFT: Final = 'gimp-menu-left'
ICON_MENU_RIGHT: Final = 'gimp-menu-right'
ICON_OBJECT_DUPLICATE: Final = 'gimp-duplicate'
ICON_OBJECT_FLIP_HORIZONTAL: Final = 'object-flip-horizontal'
ICON_OBJECT_FLIP_VERTICAL: Final = 'object-flip-vertical'
ICON_OBJECT_RESIZE: Final = 'gimp-resize'
ICON_OBJECT_ROTATE_180: Final = 'gimp-rotate-180'
ICON_OBJECT_ROTATE_270: Final = 'object-rotate-left'
ICON_OBJECT_ROTATE_90: Final = 'object-rotate-right'
ICON_OBJECT_SCALE: Final = 'gimp-scale'
ICON_PALETTE: Final = 'gtk-select-color'
ICON_PATH: Final = 'gimp-path'
ICON_PATH_STROKE: Final = 'gimp-path-stroke'
ICON_PATTERN: Final = 'gimp-pattern'
ICON_PIVOT_CENTER: Final = 'gimp-pivot-center'
ICON_PIVOT_EAST: Final = 'gimp-pivot-east'
ICON_PIVOT_NORTH: Final = 'gimp-pivot-north'
ICON_PIVOT_NORTH_EAST: Final = 'gimp-pivot-north-east'
ICON_PIVOT_NORTH_WEST: Final = 'gimp-pivot-north-west'
ICON_PIVOT_SOUTH: Final = 'gimp-pivot-south'
ICON_PIVOT_SOUTH_EAST: Final = 'gimp-pivot-south-east'
ICON_PIVOT_SOUTH_WEST: Final = 'gimp-pivot-south-west'
ICON_PIVOT_WEST: Final = 'gimp-pivot-west'
ICON_PLUGIN: Final = 'gimp-plugin'
ICON_PREFERENCES_SYSTEM: Final = 'preferences-system'
ICON_PROCESS_STOP: Final = 'process-stop'
ICON_QUICK_MASK_OFF: Final = 'gimp-quick-mask-off'
ICON_QUICK_MASK_ON: Final = 'gimp-quick-mask-on'
ICON_RECORD: Final = 'media-record'
ICON_RESET: Final = 'gimp-reset'
ICON_SAMPLE_POINT: Final = 'gimp-sample-point'
ICON_SELECTION: Final = 'gimp-selection'
ICON_SELECTION_ADD: Final = 'gimp-selection-add'
ICON_SELECTION_ALL: Final = 'gimp-selection-all'
ICON_SELECTION_BORDER: Final = 'gimp-selection-border'
ICON_SELECTION_GROW: Final = 'gimp-selection-grow'
ICON_SELECTION_INTERSECT: Final = 'gimp-selection-intersect'
ICON_SELECTION_NONE: Final = 'gimp-selection-none'
ICON_SELECTION_REPLACE: Final = 'gimp-selection-replace'
ICON_SELECTION_SHRINK: Final = 'gimp-selection-shrink'
ICON_SELECTION_STROKE: Final = 'gimp-selection-stroke'
ICON_SELECTION_SUBTRACT: Final = 'gimp-selection-subtract'
ICON_SELECTION_TO_CHANNEL: Final = 'gimp-selection-to-channel'
ICON_SELECTION_TO_PATH: Final = 'gimp-selection-to-path'
ICON_SHAPE_CIRCLE: Final = 'gimp-shape-circle'
ICON_SHAPE_DIAMOND: Final = 'gimp-shape-diamond'
ICON_SHAPE_SQUARE: Final = 'gimp-shape-square'
ICON_SHRED: Final = 'gimp-shred'
ICON_SMARTPHONE: Final = 'gimp-smartphone'
ICON_SYMMETRY: Final = 'gimp-symmetry'
ICON_SYSTEM_RUN: Final = 'system-run'
ICON_TEMPLATE: Final = 'gimp-template'
ICON_TEXTURE: Final = 'gimp-texture'
ICON_TOOL_AIRBRUSH: Final = 'gimp-tool-airbrush'
ICON_TOOL_ALIGN: Final = 'gimp-tool-align'
ICON_TOOL_BLUR: Final = 'gimp-tool-blur'
ICON_TOOL_BRIGHTNESS_CONTRAST: Final = 'gimp-tool-brightness-contrast'
ICON_TOOL_BUCKET_FILL: Final = 'gimp-tool-bucket-fill'
ICON_TOOL_BY_COLOR_SELECT: Final = 'gimp-tool-by-color-select'
ICON_TOOL_CAGE: Final = 'gimp-tool-cage'
ICON_TOOL_CLONE: Final = 'gimp-tool-clone'
ICON_TOOL_COLORIZE: Final = 'gimp-tool-colorize'
ICON_TOOL_COLOR_BALANCE: Final = 'gimp-tool-color-balance'
ICON_TOOL_COLOR_PICKER: Final = 'gimp-tool-color-picker'
ICON_TOOL_COLOR_TEMPERATURE: Final = 'gimp-tool-color-temperature'
ICON_TOOL_CROP: Final = 'gimp-tool-crop'
ICON_TOOL_CURVES: Final = 'gimp-tool-curves'
ICON_TOOL_DESATURATE: Final = 'gimp-tool-desaturate'
ICON_TOOL_DODGE: Final = 'gimp-tool-dodge'
ICON_TOOL_ELLIPSE_SELECT: Final = 'gimp-tool-ellipse-select'
ICON_TOOL_ERASER: Final = 'gimp-tool-eraser'
ICON_TOOL_EXPOSURE: Final = 'gimp-tool-exposure'
ICON_TOOL_FLIP: Final = 'gimp-tool-flip'
ICON_TOOL_FOREGROUND_SELECT: Final = 'gimp-tool-foreground-select'
ICON_TOOL_FREE_SELECT: Final = 'gimp-tool-free-select'
ICON_TOOL_FUZZY_SELECT: Final = 'gimp-tool-fuzzy-select'
ICON_TOOL_GRADIENT: Final = 'gimp-tool-gradient'
ICON_TOOL_HANDLE_TRANSFORM: Final = 'gimp-tool-handle-transform'
ICON_TOOL_HEAL: Final = 'gimp-tool-heal'
ICON_TOOL_HUE_SATURATION: Final = 'gimp-tool-hue-saturation'
ICON_TOOL_INK: Final = 'gimp-tool-ink'
ICON_TOOL_ISCISSORS: Final = 'gimp-tool-iscissors'
ICON_TOOL_LEVELS: Final = 'gimp-tool-levels'
ICON_TOOL_MEASURE: Final = 'gimp-tool-measure'
ICON_TOOL_MOVE: Final = 'gimp-tool-move'
ICON_TOOL_MYPAINT_BRUSH: Final = 'gimp-tool-mypaint-brush'
ICON_TOOL_N_POINT_DEFORMATION: Final = 'gimp-tool-n-point-deformation'
ICON_TOOL_OFFSET: Final = 'gimp-tool-offset'
ICON_TOOL_PAINTBRUSH: Final = 'gimp-tool-paintbrush'
ICON_TOOL_PAINT_SELECT: Final = 'gimp-tool-paint-select'
ICON_TOOL_PATH: Final = 'gimp-tool-path'
ICON_TOOL_PENCIL: Final = 'gimp-tool-pencil'
ICON_TOOL_PERSPECTIVE: Final = 'gimp-tool-perspective'
ICON_TOOL_PERSPECTIVE_CLONE: Final = 'gimp-tool-perspective-clone'
ICON_TOOL_POSTERIZE: Final = 'gimp-tool-posterize'
ICON_TOOL_PRESET: Final = 'gimp-tool-preset'
ICON_TOOL_RECT_SELECT: Final = 'gimp-tool-rect-select'
ICON_TOOL_ROTATE: Final = 'gimp-tool-rotate'
ICON_TOOL_SCALE: Final = 'gimp-tool-scale'
ICON_TOOL_SEAMLESS_CLONE: Final = 'gimp-tool-seamless-clone'
ICON_TOOL_SHADOWS_HIGHLIGHTS: Final = 'gimp-tool-shadows-highlights'
ICON_TOOL_SHEAR: Final = 'gimp-tool-shear'
ICON_TOOL_SMUDGE: Final = 'gimp-tool-smudge'
ICON_TOOL_TEXT: Final = 'gimp-tool-text'
ICON_TOOL_THRESHOLD: Final = 'gimp-tool-threshold'
ICON_TOOL_TRANSFORM_3D: Final = 'gimp-tool-transform-3d'
ICON_TOOL_UNIFIED_TRANSFORM: Final = 'gimp-tool-unified-transform'
ICON_TOOL_WARP: Final = 'gimp-tool-warp'
ICON_TOOL_ZOOM: Final = 'gimp-tool-zoom'
ICON_TRANSFORM_3D_CAMERA: Final = 'gimp-transform-3d-camera'
ICON_TRANSFORM_3D_MOVE: Final = 'gimp-transform-3d-move'
ICON_TRANSFORM_3D_ROTATE: Final = 'gimp-transform-3d-rotate'
ICON_TRANSPARENCY: Final = 'gimp-transparency'
ICON_VIDEO: Final = 'gimp-video'
ICON_VIEW_FULLSCREEN: Final = 'view-fullscreen'
ICON_VIEW_REFRESH: Final = 'view-refresh'
ICON_VIEW_SHRINK_WRAP: Final = 'view-shrink-wrap'
ICON_VIEW_ZOOM_FILL: Final = 'view-zoom-fill'
ICON_VISIBLE: Final = 'gimp-visible'
ICON_WEB: Final = 'gimp-web'
ICON_WILBER: Final = 'gimp-wilber'
ICON_WILBER_EEK: Final = 'gimp-wilber-eek'
ICON_WINDOW_CLOSE: Final = 'window-close'
ICON_WINDOW_MOVE_TO_SCREEN: Final = 'gimp-move-to-screen'
ICON_WINDOW_NEW: Final = 'window-new'
ICON_ZOOM_FIT_BEST: Final = 'zoom-fit-best'
ICON_ZOOM_FOLLOW_WINDOW: Final = 'gimp-zoom-follow-window'
ICON_ZOOM_IN: Final = 'zoom-in'
ICON_ZOOM_ORIGINAL: Final = 'zoom-original'
ICON_ZOOM_OUT: Final = 'zoom-out'

def cairo_set_focus_line_pattern(cr: cairo.Context[_SomeSurface], widget: Gtk.Widget) -> bool: ...
def cairo_set_source_color(cr: cairo.Context[_SomeSurface], color: Gegl.Color, config: Gimp.ColorConfig, softproof: bool, widget: Gtk.Widget | None = None) -> None: ...
def cairo_surface_create_from_pixbuf(pixbuf: GdkPixbuf.Pixbuf) -> cairo.Surface: ...
def context_help(widget: Gtk.Widget) -> None: ...
def coordinates_new(unit: Gimp.Unit, unit_format: str, menu_show_pixels: bool, menu_show_percent: bool, spinbutton_width: int, update_policy: _SizeEntryUpdatePolicyValueType, chainbutton_active: bool, chain_constrains_ratio: bool, xlabel: str, x: float, xres: float, lower_boundary_x: float, upper_boundary_x: float, xsize_0: float, xsize_100: float, ylabel: str, y: float, yres: float, lower_boundary_y: float, upper_boundary_y: float, ysize_0: float, ysize_100: float) -> Gtk.Widget: ...
def double_adjustment_update(adjustment: Gtk.Adjustment) -> float: ...
def enum_icon_box_new(enum_type: type[Any], icon_prefix: str, icon_size: Gtk._IconSizeValueType, callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def enum_icon_box_new_with_range(enum_type: type[Any], minimum: int, maximum: int, icon_prefix: str, icon_size: Gtk._IconSizeValueType, callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def enum_icon_box_set_child_padding(icon_box: Gtk.Widget, xpad: int, ypad: int) -> None: ...
def enum_icon_box_set_icon_size(icon_box: Gtk.Widget, icon_size: Gtk._IconSizeValueType) -> None: ...
def enum_radio_box_new(enum_type: type[Any], callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def enum_radio_box_new_with_range(enum_type: type[Any], minimum: int, maximum: int, callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def enum_radio_frame_new(enum_type: type[Any], label_widget: Gtk.Widget | None = None, callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def enum_radio_frame_new_with_range(enum_type: type[Any], minimum: int, maximum: int, label_widget: Gtk.Widget | None = None, callback: Callable[[], None] | None = None, *callback_data: Unpack[_DataTs]) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def event_triggers_context_menu(event: Gdk.Event, on_release: bool) -> bool: ...
def float_adjustment_update(adjustment: Gtk.Adjustment) -> float: ...
def get_monitor_at_pointer() -> Gdk.Monitor: ...
def grid_attach_aligned(grid: Gtk.Grid, left: int, top: int, label_text: str, label_xalign: float, label_yalign: float, widget: Gtk.Widget, widget_columns: int) -> Gtk.Widget: ...
def help_connect(widget: Gtk.Widget, tooltip: str | None, help_func: Callable[[str, Unpack[_DataTs]], None], help_id: str, *help_data: Unpack[_DataTs]) -> None: ...
def help_id_quark() -> int: ...
def help_set_help_data(widget: Gtk.Widget, tooltip: str | None, help_id: str) -> None: ...
def help_set_help_data_with_markup(widget: Gtk.Widget, tooltip: str, help_id: str) -> None: ...
def icons_init() -> None: ...
def icons_set_icon_theme(path: Gio.File) -> bool: ...
def init(prog_name: str) -> None: ...
def int_adjustment_update(adjustment: Gtk.Adjustment) -> int: ...
def int_radio_group_set_active(radio_button: Gtk.RadioButton, item_data: int) -> None: ...
def monitor_get_color_profile(monitor: Gdk.Monitor) -> Gimp.ColorProfile | None: ...
def proc_view_new(procedure_name: str) -> Gtk.Widget: ...
def prop_boolean_combo_box_new(config: GObject.Object, property_name: str, true_text: str, false_text: str) -> Gtk.Widget: ...
def prop_boolean_radio_frame_new(config: GObject.Object, property_name: str, title: str | None, true_text: str, false_text: str) -> Gtk.Widget: ...
def prop_brush_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_check_button_new(config: GObject.Object, property_name: str, label: str | None = None) -> Gtk.Widget: ...
def prop_choice_combo_box_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_choice_radio_frame_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_color_area_new(config: GObject.Object, property_name: str, width: int, height: int, type: _ColorAreaTypeValueType) -> Gtk.Widget: ...
def prop_color_select_new(config: GObject.Object, property_name: str, width: int, height: int, type: _ColorAreaTypeValueType) -> Gtk.Widget: ...
def prop_coordinates_connect(config: GObject.Object, x_property_name: str, y_property_name: str, unit_property_name: str, sizeentry: Gtk.Widget, chainbutton: Gtk.Widget, xresolution: float, yresolution: float) -> bool: ...
def prop_coordinates_new(config: GObject.Object, x_property_name: str, y_property_name: str, unit_property_name: str, unit_format: str, update_policy: _SizeEntryUpdatePolicyValueType, xresolution: float, yresolution: float, has_chainbutton: bool) -> Gtk.Widget: ...
def prop_drawable_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_entry_new(config: GObject.Object, property_name: str, max_len: int) -> Gtk.Widget: ...
def prop_enum_check_button_new(config: GObject.Object, property_name: str, label: str | None, false_value: int, true_value: int) -> Gtk.Widget: ...
def prop_enum_combo_box_new(config: GObject.Object, property_name: str, minimum: int, maximum: int) -> Gtk.Widget: ...
def prop_enum_icon_box_new(config: GObject.Object, property_name: str, icon_prefix: str, minimum: int, maximum: int) -> Gtk.Widget: ...
def prop_enum_label_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_enum_radio_box_new(config: GObject.Object, property_name: str, minimum: int, maximum: int) -> Gtk.Widget: ...
def prop_enum_radio_frame_new(config: GObject.Object, property_name: str, title: str | None, minimum: int, maximum: int) -> Gtk.Widget: ...
def prop_expander_new(config: GObject.Object, property_name: str, label: str | None = None) -> Gtk.Widget: ...
def prop_file_chooser_button_new(config: GObject.Object, property_name: str, title: str | None, action: Gtk._FileChooserActionValueType) -> Gtk.Widget: ...
def prop_file_chooser_button_new_with_dialog(config: GObject.Object, property_name: str, dialog: Gtk.Widget) -> Gtk.Widget: ...
def prop_file_chooser_new(config: GObject.Object, property_name: str, label: str | None = None, title: str | None = None) -> Gtk.Widget: ...
def prop_font_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_gradient_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_hscale_new(config: GObject.Object, property_name: str, step_increment: float, page_increment: float, digits: int) -> Gtk.Widget: ...
def prop_icon_image_new(config: GObject.Object, property_name: str, icon_size: Gtk._IconSizeValueType) -> Gtk.Widget: ...
def prop_image_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_int_combo_box_new(config: GObject.Object, property_name: str, store: IntStore) -> Gtk.Widget: ...
def prop_int_radio_frame_new(config: GObject.Object, property_name: str, title: str | None, store: IntStore) -> Gtk.Widget: ...
def prop_item_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_label_color_new(config: GObject.Object, property_name: str, editable: bool) -> Gtk.Widget: ...
def prop_label_entry_new(config: GObject.Object, property_name: str, max_len: int) -> Gtk.Widget: ...
def prop_label_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_label_spin_new(config: GObject.Object, property_name: str, digits: int) -> Gtk.Widget: ...
def prop_memsize_entry_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_palette_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_path_editor_new(config: GObject.Object, path_property_name: str, writable_property_name: str, filechooser_title: str) -> Gtk.Widget: ...
def prop_pattern_chooser_new(config: GObject.Object, property_name: str, chooser_title: str | None = None) -> Gtk.Widget: ...
def prop_pointer_combo_box_new(config: GObject.Object, property_name: str, store: IntStore) -> Gtk.Widget: ...
def prop_scale_entry_new(config: GObject.Object, property_name: str, label: str | None, factor: float, limit_scale: bool, lower_limit: float, upper_limit: float) -> Gtk.Widget: ...
def prop_size_entry_new(config: GObject.Object, property_name: str, property_is_pixel: bool, unit_property_name: str, unit_format: str, update_policy: _SizeEntryUpdatePolicyValueType, resolution: float) -> Gtk.Widget: ...
def prop_spin_button_new(config: GObject.Object, property_name: str, step_increment: float, page_increment: float, digits: int) -> Gtk.Widget: ...
def prop_spin_scale_new(config: GObject.Object, property_name: str, step_increment: float, page_increment: float, digits: int) -> Gtk.Widget: ...
def prop_string_combo_box_new(config: GObject.Object, property_name: str, model: Gtk.TreeModel, id_column: int, label_column: int) -> Gtk.Widget: ...
def prop_switch_new(config: GObject.Object, property_name: str, label: str) -> tuple[Gtk.Widget, Gtk.Widget, Gtk.Widget]: ...
def prop_text_buffer_new(config: GObject.Object, property_name: str, max_len: int) -> Gtk.TextBuffer: ...
def prop_toggle_new(config: GObject.Object, property_name: str, icon_name: str, label: str) -> tuple[Gtk.Widget, Gtk.Widget]: ...
def prop_unit_combo_box_new(config: GObject.Object, property_name: str) -> Gtk.Widget: ...
def prop_widget_set_factor(widget: Gtk.Widget, factor: float, step_increment: float, page_increment: float, digits: int) -> None: ...
def query_boolean_box(title: str, parent: Gtk.Widget, help_func: Callable[[str, Any | None], None], help_id: str, icon_name: str, message: str, true_button: str, false_button: str, object: GObject.Object, signal: str, callback: Callable[[Gtk.Widget, bool, Unpack[_DataTs]], None], *data: Unpack[_DataTs]) -> Gtk.Widget: ...
def query_double_box(title: str, parent: Gtk.Widget, help_func: Callable[[str, Any | None], None], help_id: str, message: str, initial: float, lower: float, upper: float, digits: int, object: GObject.Object, signal: str, callback: Callable[[Gtk.Widget, float, Unpack[_DataTs]], None], *data: Unpack[_DataTs]) -> Gtk.Widget: ...
def query_int_box(title: str, parent: Gtk.Widget, help_func: Callable[[str, Any | None], None], help_id: str, message: str, initial: int, lower: int, upper: int, object: GObject.Object, signal: str, callback: Callable[[Gtk.Widget, int, Unpack[_DataTs]], None], *data: Unpack[_DataTs]) -> Gtk.Widget: ...
def query_size_box(title: str, parent: Gtk.Widget, help_func: Callable[[str, Any | None], None], help_id: str, message: str, initial: float, lower: float, upper: float, digits: int, unit: Gimp.Unit, resolution: float, dot_for_dot: bool, object: GObject.Object, signal: str, callback: Callable[[Gtk.Widget, float, Gimp.Unit, Unpack[_DataTs]], None], *data: Unpack[_DataTs]) -> Gtk.Widget: ...
def query_string_box(title: str, parent: Gtk.Widget, help_func: Callable[[str, Any | None], None], help_id: str, message: str, initial: str, object: GObject.Object, signal: str, callback: Callable[[Gtk.Widget, str, Unpack[_DataTs]], None], *data: Unpack[_DataTs]) -> Gtk.Widget: ...
def radio_button_update(widget: Gtk.Widget) -> int: ...
def random_seed_new(seed: int, random_seed: bool) -> Gtk.Widget: ...
def scroll_adjustment_values(sevent: Gdk.EventScroll, hadj: Gtk.Adjustment | None = None, vadj: Gtk.Adjustment | None = None) -> tuple[float, float]: ...
def standard_help_func(help_id: str, help_data: int | Any | None = None) -> None: ...
def toggle_button_update(widget: Gtk.Widget) -> bool: ...
def uint_adjustment_update(adjustment: Gtk.Adjustment) -> int: ...
def widget_animation_enabled() -> bool: ...
def widget_free_native_handle(widget: Gtk.Widget, window_handle: GLib.Bytes) -> GLib.Bytes: ...
def widget_get_color_profile(widget: Gtk.Widget) -> Gimp.ColorProfile | None: ...
def widget_get_color_transform(widget: Gtk.Widget, config: Gimp.ColorConfig, src_profile: Gimp.ColorProfile, src_format: Babl.Object, dest_format: Babl.Object, softproof_profile: Gimp.ColorProfile, proof_intent: Gimp._ColorRenderingIntentValueType, proof_bpc: bool) -> Gimp.ColorTransform | None: ...
def widget_get_monitor(widget: Gtk.Widget) -> Gdk.Monitor: ...
def widget_get_render_space(widget: Gtk.Widget, config: Gimp.ColorConfig) -> Babl.Object: ...
def widget_set_native_handle(widget: Gtk.Widget, window_handle: GLib.Bytes) -> GLib.Bytes: ...
def widget_track_monitor(widget: Gtk.Widget, monitor_changed_callback: Callable[[], None], *user_data: Unpack[_DataTs]) -> None: ...
def widgets_error_quark() -> int: ...
def window_set_transient(window: Gtk.Window) -> None: ...
def window_set_transient_for(window: Gtk.Window, handle: GLib.Bytes) -> None: ...
def window_set_transient_for_display(window: Gtk.Window, display: Gimp.Display) -> None: ...
def zoom_button_new(model: ZoomModel, zoom_type: _ZoomTypeValueType, icon_size: Gtk._IconSizeValueType) -> Gtk.Widget: ...

class AspectPreview(Preview):
    """
    :Constructors:

    ::

        AspectPreview(**properties)
        new_from_drawable(drawable:Gimp.Drawable) -> Gtk.Widget

    Object GimpAspectPreview

    Properties from GimpAspectPreview:
      drawable -> GimpDrawable: Drawable
        The drawable this preview is attached to

    Signals from GimpPreview:
      invalidated ()

    Properties from GimpPreview:
      update -> gboolean: Update
        Whether the preview should update automatically

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Preview.Props):
        @property
        def drawable(self) -> Gimp.Drawable | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, drawable: Gimp.Drawable | None = ..., orientation: Gtk._OrientationValueType = ..., update: bool = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new_from_drawable(cls, drawable: Gimp.Drawable) -> AspectPreview: ...
class AspectPreviewClass(_gi.Struct):
    """
    :Constructors:

    ::

        AspectPreviewClass()
    """
    @property
    def parent_class(self) -> PreviewClass: ...
class Browser(Gtk.Paned):
    """
    :Constructors:

    ::

        Browser(**properties)
        new() -> Gtk.Widget

    Object GimpBrowser

    Signals from GimpBrowser:
      search (gchararray, gint)
      stop-search ()

    Signals from GtkPaned:
      cycle-child-focus (gboolean) -> gboolean
      toggle-handle-focus () -> gboolean
      move-handle (GtkScrollType) -> gboolean
      cycle-handle-focus (gboolean) -> gboolean
      accept-position () -> gboolean
      cancel-position () -> gboolean

    Properties from GtkPaned:
      position -> gint: Position
        Position of paned separator in pixels (0 means all the way to the left/top)
      position-set -> gboolean: Position Set
        TRUE if the Position property should be used
      min-position -> gint: Minimal Position
        Smallest possible value for the "position" property
      max-position -> gint: Maximal Position
        Largest possible value for the "position" property
      wide-handle -> gboolean: Wide Handle
        Whether the paned should have a prominent handle

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Paned.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., position: int = ..., position_set: bool = ..., wide_handle: bool = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_left_vbox(self) -> Gtk.Box: ...
    def get_right_vbox(self) -> Gtk.Box: ...
    @classmethod
    def new(cls) -> Browser: ...
    def set_search_summary(self, summary: str) -> None: ...
    def set_widget(self, widget: Gtk.Widget) -> None: ...
    def show_message(self, message: str) -> None: ...
class BrowserClass(_gi.Struct):
    """
    :Constructors:

    ::

        BrowserClass()
    """
    @property
    def parent_class(self) -> Gtk.PanedClass: ...
class BrushChooser(ResourceChooser):
    """
    :Constructors:

    ::

        BrushChooser(**properties)
        new(title:str=None, label:str=None, brush:Gimp.Brush=None) -> Gtk.Widget

    Object GimpBrushChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ResourceChooser.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, brush: Gimp.Brush | None = None) -> BrushChooser: ...
class BrushChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        BrushChooserClass()
    """
    @property
    def parent_class(self) -> ResourceChooserClass: ...
class BusyBox(Gtk.Box):
    """
    :Constructors:

    ::

        BusyBox(**properties)
        new(message:str=None) -> Gtk.Widget

    Object GimpBusyBox

    Properties from GimpBusyBox:
      message -> gchararray: Message
        The message to display

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        message: str
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, message: str = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_message(self) -> str: ...
    @classmethod
    def new(cls, message: str | None = None) -> BusyBox: ...
    def set_message(self, message: str) -> None: ...
class BusyBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        BusyBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class Button(Gtk.Button):
    """
    :Constructors:

    ::

        Button(**properties)
        new() -> Gtk.Widget

    Object GimpButton

    Signals from GimpButton:
      extended-clicked (GdkModifierType)

    Signals from GtkButton:
      activate ()
      pressed ()
      released ()
      clicked ()
      enter ()
      leave ()

    Properties from GtkButton:
      label -> gchararray: Label
        Text of the label widget inside the button, if the button contains a label widget
      image -> GtkWidget: Image widget
        Child widget to appear next to the button text
      relief -> GtkReliefStyle: Border relief
        The border relief style
      use-underline -> gboolean: Use underline
        If set, an underline in the text indicates the next character should be used for the mnemonic accelerator key
      use-stock -> gboolean: Use stock
        If set, the label is used to pick a stock item instead of being displayed
      xalign -> gfloat: Horizontal alignment for child
        Horizontal position of child in available space. 0.0 is left aligned, 1.0 is right aligned
      yalign -> gfloat: Vertical alignment for child
        Vertical position of child in available space. 0.0 is top aligned, 1.0 is bottom aligned
      image-position -> GtkPositionType: Image position
        The position of the image relative to the text
      always-show-image -> gboolean: Always show image
        Whether the image will always be shown

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Button.Props):
        action_name: str | None
        @property
        def action_target(self) -> GLib.Variant | None: ...
        @action_target.setter
        def action_target(self, value: GLib.Variant) -> None: ...
        related_action: Gtk.Action
        use_action_appearance: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Button: ...
    def __init__(self, *, action_name: str | None = ..., action_target: GLib.Variant = ..., related_action: Gtk.Action = ..., use_action_appearance: bool = ..., always_show_image: bool = ..., image: Gtk.Widget | None = ..., image_position: Gtk._PositionTypeValueType = ..., label: str = ..., relief: Gtk._ReliefStyleValueType = ..., use_stock: bool = ..., use_underline: bool = ..., xalign: float = ..., yalign: float = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_extended_clicked(self, modifier_state: Gdk._ModifierTypeValueType, /) -> None: ...
    def extended_clicked(self, modifier_state: Gdk._ModifierTypeValueType) -> None: ...
    @classmethod
    def new(cls) -> Button: ...
class ButtonClass(_gi.Struct):
    """
    :Constructors:

    ::

        ButtonClass()
    """
    @property
    def parent_class(self) -> Gtk.ButtonClass: ...
    @property
    def extended_clicked(self) -> Callable[[Button, Gdk._ModifierTypeValueType], None]: ...
class CellRendererColor(Gtk.CellRenderer):
    """
    :Constructors:

    ::

        CellRendererColor(**properties)
        new() -> Gtk.CellRenderer

    Object GimpCellRendererColor

    Properties from GimpCellRendererColor:
      color -> GeglColor: Color
        The displayed color
      opaque -> gboolean: Opaque
        Whether to show transparency
      icon-size -> gint: Icon Size
        The cell's size

    Signals from GtkCellRenderer:
      editing-canceled ()
      editing-started (GtkCellEditable, gchararray)

    Properties from GtkCellRenderer:
      mode -> GtkCellRendererMode: mode
        Editable mode of the CellRenderer
      visible -> gboolean: visible
        Display the cell
      sensitive -> gboolean: Sensitive
        Display the cell sensitive
      xalign -> gfloat: xalign
        The x-align
      yalign -> gfloat: yalign
        The y-align
      xpad -> guint: xpad
        The xpad
      ypad -> guint: ypad
        The ypad
      width -> gint: width
        The fixed width
      height -> gint: height
        The fixed height
      is-expander -> gboolean: Is Expander
        Row has children
      is-expanded -> gboolean: Is Expanded
        Row is an expander row, and is expanded
      cell-background -> gchararray: Cell background color name
        Cell background color as a string
      cell-background-gdk -> GdkColor: Cell background color
        Cell background color as a GdkColor
      cell-background-rgba -> GdkRGBA: Cell background RGBA color
        Cell background color as a GdkRGBA
      cell-background-set -> gboolean: Cell background set
        Whether the cell background color is set
      editing -> gboolean: Editing
        Whether the cell renderer is currently in editing mode

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.CellRenderer.Props):
        color: Gegl.Color | None
        icon_size: int
        opaque: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, color: Gegl.Color | None = ..., icon_size: int = ..., opaque: bool = ..., cell_background: str | None = ..., cell_background_gdk: Gdk.Color | None = ..., cell_background_rgba: Gdk.RGBA | None = ..., cell_background_set: bool = ..., height: int = ..., is_expanded: bool = ..., is_expander: bool = ..., mode: Gtk._CellRendererModeValueType = ..., sensitive: bool = ..., visible: bool = ..., width: int = ..., xalign: float = ..., xpad: int = ..., yalign: float = ..., ypad: int = ...) -> None: ...
    @classmethod
    def new(cls) -> CellRendererColor: ...
class CellRendererColorClass(_gi.Struct):
    """
    :Constructors:

    ::

        CellRendererColorClass()
    """
    @property
    def parent_class(self) -> Gtk.CellRendererClass: ...
class CellRendererToggle(Gtk.CellRendererToggle):
    """
    :Constructors:

    ::

        CellRendererToggle(**properties)
        new(icon_name:str) -> Gtk.CellRenderer

    Object GimpCellRendererToggle

    Signals from GimpCellRendererToggle:
      clicked (gchararray, GdkModifierType)

    Properties from GimpCellRendererToggle:
      icon-name -> gchararray: Icon Name
        The icon to display
      icon-size -> gint: Icon Size
        The desired icon size to use in pixel (before applying scaling factor)
      override-background -> gboolean: Override Background
        Draw the background if the row is selected

    Signals from GtkCellRendererToggle:
      toggled (gchararray)

    Properties from GtkCellRendererToggle:
      activatable -> gboolean: Activatable
        The toggle button can be activated
      active -> gboolean: Toggle state
        The toggle state of the button
      radio -> gboolean: Radio state
        Draw the toggle button as a radio button
      inconsistent -> gboolean: Inconsistent state
        The inconsistent state of the button
      indicator-size -> gint: Indicator size
        Size of check or radio indicator

    Signals from GtkCellRenderer:
      editing-canceled ()
      editing-started (GtkCellEditable, gchararray)

    Properties from GtkCellRenderer:
      mode -> GtkCellRendererMode: mode
        Editable mode of the CellRenderer
      visible -> gboolean: visible
        Display the cell
      sensitive -> gboolean: Sensitive
        Display the cell sensitive
      xalign -> gfloat: xalign
        The x-align
      yalign -> gfloat: yalign
        The y-align
      xpad -> guint: xpad
        The xpad
      ypad -> guint: ypad
        The ypad
      width -> gint: width
        The fixed width
      height -> gint: height
        The fixed height
      is-expander -> gboolean: Is Expander
        Row has children
      is-expanded -> gboolean: Is Expanded
        Row is an expander row, and is expanded
      cell-background -> gchararray: Cell background color name
        Cell background color as a string
      cell-background-gdk -> GdkColor: Cell background color
        Cell background color as a GdkColor
      cell-background-rgba -> GdkRGBA: Cell background RGBA color
        Cell background color as a GdkRGBA
      cell-background-set -> gboolean: Cell background set
        Whether the cell background color is set
      editing -> gboolean: Editing
        Whether the cell renderer is currently in editing mode

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.CellRendererToggle.Props):
        icon_name: str | None
        icon_size: int
        override_background: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, icon_name: str | None = ..., icon_size: int = ..., override_background: bool = ..., activatable: bool = ..., active: bool = ..., inconsistent: bool = ..., indicator_size: int = ..., radio: bool = ..., cell_background: str | None = ..., cell_background_gdk: Gdk.Color | None = ..., cell_background_rgba: Gdk.RGBA | None = ..., cell_background_set: bool = ..., height: int = ..., is_expanded: bool = ..., is_expander: bool = ..., mode: Gtk._CellRendererModeValueType = ..., sensitive: bool = ..., visible: bool = ..., width: int = ..., xalign: float = ..., xpad: int = ..., yalign: float = ..., ypad: int = ...) -> None: ...
    def clicked(self, path: str, state: Gdk._ModifierTypeValueType) -> None: ...
    @classmethod
    def new(cls, icon_name: str) -> CellRendererToggle: ...
class CellRendererToggleClass(_gi.Struct):
    """
    :Constructors:

    ::

        CellRendererToggleClass()
    """
    @property
    def parent_class(self) -> Gtk.CellRendererToggleClass: ...
class ChainButton(Gtk.Grid):
    """
    :Constructors:

    ::

        ChainButton(**properties)
        new(position:GimpUi.ChainPosition) -> Gtk.Widget

    Object GimpChainButton

    Signals from GimpChainButton:
      toggled ()

    Properties from GimpChainButton:
      position -> GimpChainPosition: Position
        The chain's position
      icon-size -> GtkIconSize: Icon Size
        The chain's icon size
      active -> gboolean: Active
        The chain's toggled state

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Grid.Props):
        active: bool
        @property
        def icon_size(self) -> Gtk.IconSize: ...
        @icon_size.setter
        def icon_size(self, value: Gtk._IconSizeValueType) -> None: ...
        @property
        def position(self) -> ChainPosition: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, active: bool = ..., icon_size: Gtk._IconSizeValueType = ..., position: _ChainPositionValueType = ..., orientation: Gtk._OrientationValueType = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_active(self) -> bool: ...
    def get_button(self) -> Gtk.Button: ...
    def get_icon_size(self) -> Gtk.IconSize: ...
    @classmethod
    def new(cls, position: _ChainPositionValueType) -> ChainButton: ...
    def set_active(self, active: bool) -> None: ...
    def set_icon_size(self, size: Gtk._IconSizeValueType) -> None: ...
class ChainButtonClass(_gi.Struct):
    """
    :Constructors:

    ::

        ChainButtonClass()
    """
    @property
    def parent_class(self) -> Gtk.GridClass: ...
class ChannelComboBox(IntComboBox):
    """
    :Constructors:

    ::

        ChannelComboBox(**properties)
        new(constraint:GimpUi.ItemConstraintFunc=None) -> Gtk.Widget

    Object GimpChannelComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, constraint: Callable[[Gimp.Image, Gimp.Item, Unpack[_DataTs]], bool] | None = None, *data: Unpack[_DataTs]) -> ChannelComboBox: ...
class ColorArea(Gtk.DrawingArea):
    """
    :Constructors:

    ::

        ColorArea(**properties)
        new(color:Gegl.Color, type:GimpUi.ColorAreaType, drag_mask:Gdk.ModifierType) -> Gtk.Widget

    Object GimpColorArea

    Signals from GimpColorArea:
      color-changed ()

    Properties from GimpColorArea:
      color -> GeglColor: Color
        The displayed color
      type -> GimpColorAreaType: Type
        The type of the color area
      drag-mask -> GdkModifierType: Drag Mask
        The modifier mask that triggers dragging the color
      draw-border -> gboolean: Draw Border
        Whether to draw a thin border in the foreground color around the area

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.DrawingArea.Props):
        color: Gegl.Color
        @property
        def drag_mask(self) -> Never: ...
        @drag_mask.setter
        def drag_mask(self, value: Gdk._ModifierTypeValueType) -> None: ...
        draw_border: bool
        @property
        def type(self) -> ColorAreaType: ...
        @type.setter
        def type(self, value: _ColorAreaTypeValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, color: Gegl.Color = ..., drag_mask: Gdk._ModifierTypeValueType = ..., draw_border: bool = ..., type: _ColorAreaTypeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def enable_drag(self, drag_mask: Gdk._ModifierTypeValueType) -> None: ...
    def get_color(self) -> Gegl.Color: ...
    def has_alpha(self) -> bool: ...
    @classmethod
    def new(cls, color: Gegl.Color, type: _ColorAreaTypeValueType, drag_mask: Gdk._ModifierTypeValueType) -> ColorArea: ...
    def set_color(self, color: Gegl.Color) -> None: ...
    def set_color_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_draw_border(self, draw_border: bool) -> None: ...
    def set_out_of_gamut(self, out_of_gamut: bool) -> None: ...
    def set_type(self, type: _ColorAreaTypeValueType) -> None: ...
class ColorAreaClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorAreaClass()
    """
    @property
    def parent_class(self) -> Gtk.DrawingAreaClass: ...
class ColorButton(Button):
    """
    :Constructors:

    ::

        ColorButton(**properties)
        new(title:str, width:int, height:int, color:Gegl.Color, type:GimpUi.ColorAreaType) -> Gtk.Widget

    Object GimpColorButton

    Signals from GimpColorButton:
      color-changed ()

    Properties from GimpColorButton:
      title -> gchararray: Title
        The title to be used for the color selection dialog
      color -> GeglColor: Color
        The color displayed in the button's color area
      type -> GimpColorAreaType: Type
        The type of the button's color area
      continuous-update -> gboolean: Contiguous Update
        The update policy of the color button
      area-width -> gint: Area Width
        The minimum width of the button's GimpColorArea
      area-height -> gint: Area Height
        The minimum height of the button's GimpColorArea
      color-config -> GimpColorConfig: Color Config
        The color config object used

    Signals from GimpButton:
      extended-clicked (GdkModifierType)

    Signals from GtkButton:
      activate ()
      pressed ()
      released ()
      clicked ()
      enter ()
      leave ()

    Properties from GtkButton:
      label -> gchararray: Label
        Text of the label widget inside the button, if the button contains a label widget
      image -> GtkWidget: Image widget
        Child widget to appear next to the button text
      relief -> GtkReliefStyle: Border relief
        The border relief style
      use-underline -> gboolean: Use underline
        If set, an underline in the text indicates the next character should be used for the mnemonic accelerator key
      use-stock -> gboolean: Use stock
        If set, the label is used to pick a stock item instead of being displayed
      xalign -> gfloat: Horizontal alignment for child
        Horizontal position of child in available space. 0.0 is left aligned, 1.0 is right aligned
      yalign -> gfloat: Vertical alignment for child
        Vertical position of child in available space. 0.0 is top aligned, 1.0 is bottom aligned
      image-position -> GtkPositionType: Image position
        The position of the image relative to the text
      always-show-image -> gboolean: Always show image
        Whether the image will always be shown

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Button.Props):
        @property
        def area_height(self) -> Never: ...
        @area_height.setter
        def area_height(self, value: int) -> None: ...
        @property
        def area_width(self) -> Never: ...
        @area_width.setter
        def area_width(self, value: int) -> None: ...
        color: Gegl.Color
        @property
        def color_config(self) -> Gimp.ColorConfig | None: ...
        @color_config.setter
        def color_config(self, value: Gimp.ColorConfig) -> None: ...
        continuous_update: bool
        title: str
        @property
        def type(self) -> ColorAreaType: ...
        @type.setter
        def type(self, value: _ColorAreaTypeValueType) -> None: ...
        action_name: str | None
        @property
        def action_target(self) -> GLib.Variant | None: ...
        @action_target.setter
        def action_target(self, value: GLib.Variant) -> None: ...
        related_action: Gtk.Action
        use_action_appearance: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Button: ...
    def __init__(self, *, area_height: int = ..., area_width: int = ..., color: Gegl.Color = ..., color_config: Gimp.ColorConfig = ..., continuous_update: bool = ..., title: str = ..., type: _ColorAreaTypeValueType = ..., action_name: str | None = ..., action_target: GLib.Variant = ..., related_action: Gtk.Action = ..., use_action_appearance: bool = ..., always_show_image: bool = ..., image: Gtk.Widget | None = ..., image_position: Gtk._PositionTypeValueType = ..., label: str = ..., relief: Gtk._ReliefStyleValueType = ..., use_stock: bool = ..., use_underline: bool = ..., xalign: float = ..., yalign: float = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_color_changed(self) -> None: ...
    def do_get_action_type(self) -> type[Any]: ...
    def get_action_group(self) -> Gio.SimpleActionGroup: ...
    def get_color(self) -> Gegl.Color: ...
    def get_title(self) -> str: ...
    def get_update(self) -> bool: ...
    def has_alpha(self) -> bool: ...
    @classmethod
    def new(cls, title: str, width: int, height: int, color: Gegl.Color, type: _ColorAreaTypeValueType) -> ColorButton: ...
    def set_color(self, color: Gegl.Color) -> None: ...
    def set_color_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_title(self, title: str) -> None: ...
    def set_type(self, type: _ColorAreaTypeValueType) -> None: ...
    def set_update(self, continuous: bool) -> None: ...
class ColorButtonClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorButtonClass()
    """
    @property
    def parent_class(self) -> ButtonClass: ...
    @property
    def color_changed(self) -> Callable[[ColorButton], None]: ...
    @property
    def get_action_type(self) -> Callable[[ColorButton], type[Any]]: ...
class ColorDisplay(GObject.Object, Gimp.ConfigInterface):
    """
    :Constructors:

    ::

        ColorDisplay(**properties)

    Object GimpColorDisplay

    Signals from GimpColorDisplay:
      changed ()

    Properties from GimpColorDisplay:
      enabled -> gboolean: Enabled
        Whether this display filter is enabled
      color-config -> GimpColorConfig: Color Config
        The color config used for this filter
      color-managed -> GimpColorManaged: Color Managed
        The color managed pixel source that is filtered

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        @property
        def color_config(self) -> Gimp.ColorConfig | None: ...
        @property
        def color_managed(self) -> Gimp.ColorManaged | None: ...
        enabled: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> GObject.Object: ...
    def __init__(self, *, color_config: Gimp.ColorConfig | None = ..., color_managed: Gimp.ColorManaged | None = ..., enabled: bool = ...) -> None: ...
    def changed(self) -> None: ...
    def clone(self) -> ColorDisplay: ...
    def configure(self) -> Gtk.Widget: ...
    def configure_reset(self) -> None: ...
    def convert_buffer(self, buffer: Gegl.Buffer, area: Gegl.Rectangle) -> None: ...
    def do_changed(self) -> None: ...
    def do_configure(self) -> Gtk.Widget: ...
    def do_convert_buffer(self, buffer: Gegl.Buffer, area: Gegl.Rectangle, /) -> None: ...
    def get_config(self) -> Gimp.ColorConfig: ...
    def get_enabled(self) -> bool: ...
    def get_managed(self) -> Gimp.ColorManaged: ...
    def load_state(self, state: Gimp.Parasite) -> None: ...
    def save_state(self) -> Gimp.Parasite: ...
    def set_enabled(self, enabled: bool) -> None: ...
class ColorDisplayClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorDisplayClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
    @property
    def name(self) -> str: ...
    @property
    def help_id(self) -> str: ...
    @property
    def icon_name(self) -> str: ...
    @property
    def convert_buffer(self) -> Callable[[ColorDisplay, Gegl.Buffer, Gegl.Rectangle], None]: ...
    @property
    def configure(self) -> Callable[[ColorDisplay], Gtk.Widget]: ...
    @property
    def changed(self) -> Callable[[ColorDisplay], None]: ...
class ColorDisplayStack(GObject.Object):
    """
    :Constructors:

    ::

        ColorDisplayStack(**properties)
        new() -> GimpUi.ColorDisplayStack

    Object GimpColorDisplayStack

    Signals from GimpColorDisplayStack:
      changed ()
      added (GimpColorDisplay, gint)
      removed (GimpColorDisplay)
      reordered (GimpColorDisplay, gint)

    Signals from GObject:
      notify (GParam)
    """
    def add(self, display: ColorDisplay) -> None: ...
    def changed(self) -> None: ...
    def clone(self) -> ColorDisplayStack: ...
    def convert_buffer(self, buffer: Gegl.Buffer, area: Gegl.Rectangle) -> None: ...
    def get_filters(self) -> list[ColorDisplay]: ...
    @classmethod
    def new(cls) -> ColorDisplayStack: ...
    def remove(self, display: ColorDisplay) -> None: ...
    def reorder_down(self, display: ColorDisplay) -> None: ...
    def reorder_up(self, display: ColorDisplay) -> None: ...
class ColorDisplayStackClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorDisplayStackClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class ColorHexEntry(Gtk.Entry):
    """
    :Constructors:

    ::

        ColorHexEntry(**properties)
        new() -> Gtk.Widget

    Object GimpColorHexEntry

    Signals from GimpColorHexEntry:
      color-changed ()

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkEntry:
      activate ()
      populate-popup (GtkWidget)
      move-cursor (GtkMovementStep, gint, gboolean)
      insert-at-cursor (gchararray)
      delete-from-cursor (GtkDeleteType, gint)
      backspace ()
      cut-clipboard ()
      copy-clipboard ()
      paste-clipboard ()
      toggle-overwrite ()
      toggle-direction ()
      icon-press (GtkEntryIconPosition, GdkEvent)
      icon-release (GtkEntryIconPosition, GdkEvent)
      preedit-changed (gchararray)
      insert-emoji ()

    Properties from GtkEntry:
      buffer -> GtkEntryBuffer: Text Buffer
        Text buffer object which actually stores entry text
      cursor-position -> gint: Cursor Position
        The current position of the insertion cursor in chars
      selection-bound -> gint: Selection Bound
        The position of the opposite end of the selection from the cursor in chars
      editable -> gboolean: Editable
        Whether the entry contents can be edited
      max-length -> gint: Maximum length
        Maximum number of characters for this entry. Zero if no maximum
      visibility -> gboolean: Visibility
        FALSE displays the "invisible char" instead of the actual text (password mode)
      has-frame -> gboolean: Has Frame
        FALSE removes outside bevel from entry
      inner-border -> GtkBorder: Inner Border
        Border between text and frame. Overrides the inner-border style property
      invisible-char -> guint: Invisible character
        The character to use when masking entry contents (in "password mode")
      activates-default -> gboolean: Activates default
        Whether to activate the default widget (such as the default button in a dialog) when Enter is pressed
      width-chars -> gint: Width in chars
        Number of characters to leave space for in the entry
      max-width-chars -> gint: Maximum width in characters
        The desired maximum width of the entry, in characters
      scroll-offset -> gint: Scroll offset
        Number of pixels of the entry scrolled off the screen to the left
      text -> gchararray: Text
        The contents of the entry
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      truncate-multiline -> gboolean: Truncate multiline
        Whether to truncate multiline pastes to one line.
      shadow-type -> GtkShadowType: Shadow type
        Which kind of shadow to draw around the entry when has-frame is set
      overwrite-mode -> gboolean: Overwrite mode
        Whether new text overwrites existing text
      text-length -> guint: Text length
        Length of the text currently in the entry
      invisible-char-set -> gboolean: Invisible character set
        Whether the invisible character has been set
      caps-lock-warning -> gboolean: Caps Lock warning
        Whether password entries will show a warning when Caps Lock is on
      progress-fraction -> gdouble: Progress Fraction
        The current fraction of the task that's been completed
      progress-pulse-step -> gdouble: Progress Pulse Step
        The fraction of total entry width to move the progress bouncing block for each call to gtk_entry_progress_pulse()
      primary-icon-pixbuf -> GdkPixbuf: Primary pixbuf
        Primary pixbuf for the entry
      secondary-icon-pixbuf -> GdkPixbuf: Secondary pixbuf
        Secondary pixbuf for the entry
      primary-icon-stock -> gchararray: Primary stock ID
        Stock ID for primary icon
      secondary-icon-stock -> gchararray: Secondary stock ID
        Stock ID for secondary icon
      primary-icon-name -> gchararray: Primary icon name
        Icon name for primary icon
      secondary-icon-name -> gchararray: Secondary icon name
        Icon name for secondary icon
      primary-icon-gicon -> GIcon: Primary GIcon
        GIcon for primary icon
      secondary-icon-gicon -> GIcon: Secondary GIcon
        GIcon for secondary icon
      primary-icon-storage-type -> GtkImageType: Primary storage type
        The representation being used for primary icon
      secondary-icon-storage-type -> GtkImageType: Secondary storage type
        The representation being used for secondary icon
      primary-icon-activatable -> gboolean: Primary icon activatable
        Whether the primary icon is activatable
      secondary-icon-activatable -> gboolean: Secondary icon activatable
        Whether the secondary icon is activatable
      primary-icon-sensitive -> gboolean: Primary icon sensitive
        Whether the primary icon is sensitive
      secondary-icon-sensitive -> gboolean: Secondary icon sensitive
        Whether the secondary icon is sensitive
      primary-icon-tooltip-text -> gchararray: Primary icon tooltip text
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-text -> gchararray: Secondary icon tooltip text
        The contents of the tooltip on the secondary icon
      primary-icon-tooltip-markup -> gchararray: Primary icon tooltip markup
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-markup -> gchararray: Secondary icon tooltip markup
        The contents of the tooltip on the secondary icon
      im-module -> gchararray: IM module
        Which IM module should be used
      placeholder-text -> gchararray: Placeholder text
        Show text in the entry when it's empty and unfocused
      completion -> GtkEntryCompletion: Completion
        The auxiliary completion object
      input-purpose -> GtkInputPurpose: Purpose
        Purpose of the text field
      input-hints -> GtkInputHints: hints
        Hints for the text field behaviour
      attributes -> PangoAttrList: Attributes
        A list of style attributes to apply to the text of the label
      populate-all -> gboolean: Populate all
        Whether to emit ::populate-popup for touch popups
      tabs -> PangoTabArray: Tabs
        A list of tabstop locations to apply to the text of the entry
      show-emoji-icon -> gboolean: Emoji icon
        Whether to show an icon for Emoji
      enable-emoji-completion -> gboolean: Enable Emoji completion
        Whether to suggest Emoji replacements

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Entry.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., activates_default: bool = ..., attributes: Pango.AttrList = ..., buffer: Gtk.EntryBuffer = ..., caps_lock_warning: bool = ..., completion: Gtk.EntryCompletion | None = ..., editable: bool = ..., enable_emoji_completion: bool = ..., has_frame: bool = ..., im_module: str | None = ..., inner_border: Gtk.Border | None = ..., input_hints: Gtk._InputHintsValueType = ..., input_purpose: Gtk._InputPurposeValueType = ..., invisible_char: int = ..., invisible_char_set: bool = ..., max_length: int = ..., max_width_chars: int = ..., overwrite_mode: bool = ..., placeholder_text: str | None = ..., populate_all: bool = ..., primary_icon_activatable: bool = ..., primary_icon_gicon: Gio.Icon | None = ..., primary_icon_name: str | None = ..., primary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., primary_icon_sensitive: bool = ..., primary_icon_stock: str | None = ..., primary_icon_tooltip_markup: str | None = ..., primary_icon_tooltip_text: str | None = ..., progress_fraction: float = ..., progress_pulse_step: float = ..., secondary_icon_activatable: bool = ..., secondary_icon_gicon: Gio.Icon | None = ..., secondary_icon_name: str | None = ..., secondary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., secondary_icon_sensitive: bool = ..., secondary_icon_stock: str | None = ..., secondary_icon_tooltip_markup: str | None = ..., secondary_icon_tooltip_text: str | None = ..., shadow_type: Gtk._ShadowTypeValueType = ..., show_emoji_icon: bool = ..., tabs: Pango.TabArray = ..., text: str = ..., truncate_multiline: bool = ..., visibility: bool = ..., width_chars: int = ..., xalign: float = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_color(self) -> Gegl.Color: ...
    @classmethod
    def new(cls) -> ColorHexEntry: ...
    def set_color(self, color: Gegl.Color) -> None: ...
class ColorHexEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorHexEntryClass()
    """
    @property
    def parent_class(self) -> Gtk.EntryClass: ...
class ColorNotebook(ColorSelector):
    """
    :Constructors:

    ::

        ColorNotebook(**properties)

    Object GimpColorNotebook

    Signals from GimpColorSelector:
      color-changed (GeglColor)
      channel-changed (GimpColorSelectorChannel)
      model-visible-changed (GimpColorSelectorModel, gboolean)
      simulation (gboolean)

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ColorSelector.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def enable_simulation(self, enabled: bool) -> None: ...
    def get_current_selector(self) -> ColorSelector: ...
    def get_notebook(self) -> Gtk.Notebook: ...
    def get_selectors(self) -> list[ColorSelector]: ...
    def set_format(self, format: Babl.Object) -> None: ...
    def set_has_page(self, page_type: type[Any], has_page: bool) -> Gtk.Widget: ...
    def set_simulation(self, profile: Gimp.ColorProfile, intent: Gimp._ColorRenderingIntentValueType, bpc: bool) -> None: ...
class ColorNotebookClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorNotebookClass()
    """
    @property
    def parent_class(self) -> ColorSelectorClass: ...
class ColorProfileChooserDialog(Gtk.FileChooserDialog):
    """
    :Constructors:

    ::

        ColorProfileChooserDialog(**properties)
        new(title:str, parent:Gtk.Window, action:Gtk.FileChooserAction) -> Gtk.Widget

    Object GimpColorProfileChooserDialog

    Signals from GtkFileChooser:
      current-folder-changed ()
      selection-changed ()
      update-preview ()
      file-activated ()
      confirm-overwrite () -> GtkFileChooserConfirmation

    Signals from GtkFileChooser:
      current-folder-changed ()
      selection-changed ()
      update-preview ()
      file-activated ()
      confirm-overwrite () -> GtkFileChooserConfirmation

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.FileChooserDialog.Props):
        @property
        def action(self) -> Gtk.FileChooserAction: ...
        @action.setter
        def action(self, value: Gtk._FileChooserActionValueType) -> None: ...
        create_folders: bool
        do_overwrite_confirmation: bool
        @property
        def extra_widget(self) -> Gtk.Widget | None: ...
        @extra_widget.setter
        def extra_widget(self, value: Gtk.Widget) -> None: ...
        @property
        def filter(self) -> Gtk.FileFilter | None: ...
        @filter.setter
        def filter(self, value: Gtk.FileFilter) -> None: ...
        local_only: bool
        @property
        def preview_widget(self) -> Gtk.Widget | None: ...
        @preview_widget.setter
        def preview_widget(self, value: Gtk.Widget) -> None: ...
        preview_widget_active: bool
        select_multiple: bool
        show_hidden: bool
        use_preview_label: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, action: Gtk._FileChooserActionValueType = ..., create_folders: bool = ..., do_overwrite_confirmation: bool = ..., extra_widget: Gtk.Widget = ..., filter: Gtk.FileFilter = ..., local_only: bool = ..., preview_widget: Gtk.Widget = ..., preview_widget_active: bool = ..., select_multiple: bool = ..., show_hidden: bool = ..., use_preview_label: bool = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str, parent: Gtk.Window, action: Gtk._FileChooserActionValueType) -> ColorProfileChooserDialog: ...
class ColorProfileChooserDialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorProfileChooserDialogClass()
    """
    @property
    def parent_class(self) -> Gtk.FileChooserDialogClass: ...
class ColorProfileComboBox(Gtk.ComboBox):
    """
    :Constructors:

    ::

        ColorProfileComboBox(**properties)
        new(dialog:Gtk.Widget, history:Gio.File) -> Gtk.Widget
        new_with_model(dialog:Gtk.Widget, model:Gtk.TreeModel) -> Gtk.Widget

    Object GimpColorProfileComboBox

    Properties from GimpColorProfileComboBox:
      dialog -> GtkDialog: Dialog
        The dialog to present when selecting profiles from disk
      model -> GimpColorProfileStore: Model
        The profile store used for this combo box

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ComboBox.Props):
        @property
        def dialog(self) -> Gtk.Dialog | None: ...
        model: ColorProfileStore | None
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, dialog: Gtk.Dialog | None = ..., model: ColorProfileStore | None = ..., editing_canceled: bool = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def add_file(self, file: Gio.File, label: str) -> None: ...
    def get_active_file(self) -> Gio.File: ...
    @classmethod
    def new(cls, dialog: Gtk.Widget, history: Gio.File) -> ColorProfileComboBox: ...
    @classmethod
    def new_with_model(cls, dialog: Gtk.Widget, model: Gtk.TreeModel) -> ColorProfileComboBox: ...
    def set_active_file(self, file: Gio.File, label: str) -> None: ...
    def set_active_profile(self, profile: Gimp.ColorProfile) -> None: ...
class ColorProfileComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorProfileComboBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.ComboBoxClass: ...
class ColorProfileStore(Gtk.ListStore):
    """
    :Constructors:

    ::

        ColorProfileStore(**properties)
        new(history:Gio.File) -> Gtk.ListStore

    Object GimpColorProfileStore

    Properties from GimpColorProfileStore:
      history -> GFile: History
        Filen of the color history used to populate the profile store

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ListStore.Props):
        @property
        def history(self) -> Gio.File | None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, history: Gio.File | None = ...) -> None: ...
    def add_file(self, file: Gio.File, label: str) -> None: ...
    @classmethod
    def new(cls, history: Gio.File) -> ColorProfileStore: ...
class ColorProfileStoreClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorProfileStoreClass()
    """
    @property
    def parent_class(self) -> Gtk.ListStoreClass: ...
class ColorProfileView(Gtk.TextView):
    """
    :Constructors:

    ::

        ColorProfileView(**properties)
        new() -> Gtk.Widget

    Object GimpColorProfileView

    Signals from GtkTextView:
      populate-popup (GtkWidget)
      move-cursor (GtkMovementStep, gint, gboolean)
      insert-at-cursor (gchararray)
      delete-from-cursor (GtkDeleteType, gint)
      backspace ()
      cut-clipboard ()
      copy-clipboard ()
      paste-clipboard ()
      toggle-overwrite ()
      preedit-changed (gchararray)
      insert-emoji ()
      move-viewport (GtkScrollStep, gint)
      set-anchor ()
      select-all (gboolean)
      toggle-cursor-visible ()
      extend-selection (GtkTextExtendSelection, GtkTextIter, GtkTextIter, GtkTextIter) -> gboolean

    Properties from GtkTextView:
      pixels-above-lines -> gint: Pixels Above Lines
        Pixels of blank space above paragraphs
      pixels-below-lines -> gint: Pixels Below Lines
        Pixels of blank space below paragraphs
      pixels-inside-wrap -> gint: Pixels Inside Wrap
        Pixels of blank space between wrapped lines in a paragraph
      editable -> gboolean: Editable
        Whether the text can be modified by the user
      wrap-mode -> GtkWrapMode: Wrap Mode
        Whether to wrap lines never, at word boundaries, or at character boundaries
      justification -> GtkJustification: Justification
        Left, right, or center justification
      left-margin -> gint: Left Margin
        Width of the left margin in pixels
      right-margin -> gint: Right Margin
        Width of the right margin in pixels
      top-margin -> gint: Top Margin
        Height of the top margin in pixels
      bottom-margin -> gint: Bottom Margin
        Height of the bottom margin in pixels
      indent -> gint: Indent
        Amount to indent the paragraph, in pixels
      tabs -> PangoTabArray: Tabs
        Custom tabs for this text
      cursor-visible -> gboolean: Cursor Visible
        If the insertion cursor is shown
      buffer -> GtkTextBuffer: Buffer
        The buffer which is displayed
      overwrite -> gboolean: Overwrite mode
        Whether entered text overwrites existing contents
      accepts-tab -> gboolean: Accepts tab
        Whether Tab will result in a tab character being entered
      im-module -> gchararray: IM module
        Which IM module should be used
      input-purpose -> GtkInputPurpose: Purpose
        Purpose of the text field
      input-hints -> GtkInputHints: hints
        Hints for the text field behaviour
      populate-all -> gboolean: Populate all
        Whether to emit ::populate-popup for touch popups
      monospace -> gboolean: Monospace
        Whether to use a monospace font

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.TextView.Props):
        @property
        def hadjustment(self) -> Gtk.Adjustment: ...
        @hadjustment.setter
        def hadjustment(self, value: Gtk.Adjustment | None) -> None: ...
        @property
        def hscroll_policy(self) -> Gtk.ScrollablePolicy: ...
        @hscroll_policy.setter
        def hscroll_policy(self, value: Gtk._ScrollablePolicyValueType) -> None: ...
        @property
        def vadjustment(self) -> Gtk.Adjustment: ...
        @vadjustment.setter
        def vadjustment(self, value: Gtk.Adjustment | None) -> None: ...
        @property
        def vscroll_policy(self) -> Gtk.ScrollablePolicy: ...
        @vscroll_policy.setter
        def vscroll_policy(self, value: Gtk._ScrollablePolicyValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, hadjustment: Gtk.Adjustment | None = ..., hscroll_policy: Gtk._ScrollablePolicyValueType = ..., vadjustment: Gtk.Adjustment | None = ..., vscroll_policy: Gtk._ScrollablePolicyValueType = ..., accepts_tab: bool = ..., bottom_margin: int = ..., buffer: Gtk.TextBuffer | None = ..., cursor_visible: bool = ..., editable: bool = ..., im_module: str | None = ..., indent: int = ..., input_hints: Gtk._InputHintsValueType = ..., input_purpose: Gtk._InputPurposeValueType = ..., justification: Gtk._JustificationValueType = ..., left_margin: int = ..., monospace: bool = ..., overwrite: bool = ..., pixels_above_lines: int = ..., pixels_below_lines: int = ..., pixels_inside_wrap: int = ..., populate_all: bool = ..., right_margin: int = ..., tabs: Pango.TabArray = ..., top_margin: int = ..., wrap_mode: Gtk._WrapModeValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls) -> ColorProfileView: ...
    def set_error(self, message: str) -> None: ...
    def set_profile(self, profile: Gimp.ColorProfile) -> None: ...
class ColorProfileViewClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorProfileViewClass()
    """
    @property
    def parent_class(self) -> Gtk.TextViewClass: ...
class ColorScale(Gtk.Scale):
    """
    :Constructors:

    ::

        ColorScale(**properties)
        new(orientation:Gtk.Orientation, channel:GimpUi.ColorSelectorChannel) -> Gtk.Widget

    Object GimpColorScale

    Properties from GimpColorScale:
      channel -> GimpColorSelectorChannel: Channel
        The channel which is edited by the color scale

    Signals from GtkScale:
      format-value (gdouble) -> gchararray

    Properties from GtkScale:
      digits -> gint: Digits
        The number of decimal places that are displayed in the value
      draw-value -> gboolean: Draw Value
        Whether the current value is displayed as a string next to the slider
      has-origin -> gboolean: Has Origin
        Whether the scale has an origin
      value-pos -> GtkPositionType: Value Position
        The position in which the current value is displayed

    Signals from GtkRange:
      value-changed ()
      adjust-bounds (gdouble)
      move-slider (GtkScrollType)
      change-value (GtkScrollType, gdouble) -> gboolean

    Properties from GtkRange:
      adjustment -> GtkAdjustment: Adjustment
        The GtkAdjustment that contains the current value of this range object
      inverted -> gboolean: Inverted
        Invert direction slider moves to increase range value
      lower-stepper-sensitivity -> GtkSensitivityType: Lower stepper sensitivity
        The sensitivity policy for the stepper that points to the adjustment's lower side
      upper-stepper-sensitivity -> GtkSensitivityType: Upper stepper sensitivity
        The sensitivity policy for the stepper that points to the adjustment's upper side
      show-fill-level -> gboolean: Show Fill Level
        Whether to display a fill level indicator graphics on trough.
      restrict-to-fill-level -> gboolean: Restrict to Fill Level
        Whether to restrict the upper boundary to the fill level.
      fill-level -> gdouble: Fill Level
        The fill level.
      round-digits -> gint: Round Digits
        The number of digits to round the value to.

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Scale.Props):
        @property
        def channel(self) -> ColorSelectorChannel: ...
        @channel.setter
        def channel(self, value: _ColorSelectorChannelValueType) -> None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, channel: _ColorSelectorChannelValueType = ..., orientation: Gtk._OrientationValueType = ..., digits: int = ..., draw_value: bool = ..., has_origin: bool = ..., value_pos: Gtk._PositionTypeValueType = ..., adjustment: Gtk.Adjustment = ..., fill_level: float = ..., inverted: bool = ..., lower_stepper_sensitivity: Gtk._SensitivityTypeValueType = ..., restrict_to_fill_level: bool = ..., round_digits: int = ..., show_fill_level: bool = ..., upper_stepper_sensitivity: Gtk._SensitivityTypeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, orientation: Gtk._OrientationValueType, channel: _ColorSelectorChannelValueType) -> ColorScale: ...
    def set_channel(self, channel: _ColorSelectorChannelValueType) -> None: ...
    def set_color(self, color: Gegl.Color) -> None: ...
    def set_color_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_format(self, format: Babl.Object) -> None: ...
class ColorScaleClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorScaleClass()
    """
    @property
    def parent_class(self) -> Gtk.ScaleClass: ...
class ColorScaleEntry(ScaleEntry):
    """
    :Constructors:

    ::

        ColorScaleEntry(**properties)
        new(text:str, value:float, lower:float, upper:float, digits:int) -> Gtk.Widget

    Object GimpColorScaleEntry

    Signals from GimpLabelSpin:
      value-changed ()

    Properties from GimpLabelSpin:
      value -> gdouble: value
        Current value
      lower -> gdouble: lower
        Minimum value
      upper -> gdouble: upper
        Max value
      digits -> gint: digits
        The number of decimal places to display

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ScaleEntry.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., digits: int = ..., lower: float = ..., upper: float = ..., value: float = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, text: str, value: float, lower: float, upper: float, digits: int) -> ColorScaleEntry: ...
class ColorScaleEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorScaleEntryClass()
    """
    @property
    def parent_class(self) -> ScaleEntryClass: ...
class ColorScales(ColorSelector):
    """
    :Constructors:

    ::

        ColorScales(**properties)

    Object GimpColorScales

    Properties from GimpColorScales:
      show-rgb-u8 -> gboolean: Show RGB 0..255
        Show RGB 0..255 scales
      show-hsv -> gboolean: Show HSV
        Show HSV instead of LCH

    Signals from GimpColorSelector:
      color-changed (GeglColor)
      channel-changed (GimpColorSelectorChannel)
      model-visible-changed (GimpColorSelectorModel, gboolean)
      simulation (gboolean)

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ColorSelector.Props):
        show_hsv: bool
        show_rgb_u8: bool
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, show_hsv: bool = ..., show_rgb_u8: bool = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_show_rgb_u8(self) -> bool: ...
    def set_show_rgb_u8(self, show_rgb_u8: bool) -> None: ...
class ColorScalesClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorScalesClass()
    """
    @property
    def parent_class(self) -> ColorSelectorClass: ...
class ColorSelect(ColorSelector):
    """
    :Constructors:

    ::

        ColorSelect(**properties)

    Object GimpColorSelect

    Signals from GimpColorSelector:
      color-changed (GeglColor)
      channel-changed (GimpColorSelectorChannel)
      model-visible-changed (GimpColorSelectorModel, gboolean)
      simulation (gboolean)

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ColorSelector.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
class ColorSelectClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorSelectClass()
    """
    @property
    def parent_class(self) -> ColorSelectorClass: ...
class ColorSelection(Gtk.Box):
    """
    :Constructors:

    ::

        ColorSelection(**properties)
        new() -> Gtk.Widget

    Object GimpColorSelection

    Signals from GimpColorSelection:
      color-changed ()

    Properties from GimpColorSelection:
      config -> GimpColorConfig: Config
        The color config used by this color selection

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def config(self) -> Never: ...
        @config.setter
        def config(self, value: Gimp.ColorConfig) -> None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, config: Gimp.ColorConfig = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def color_changed(self) -> None: ...
    def get_color(self) -> Gegl.Color: ...
    def get_notebook(self) -> Gtk.Widget: ...
    def get_old_color(self) -> Gegl.Color: ...
    def get_right_vbox(self) -> Gtk.Box: ...
    def get_show_alpha(self) -> bool: ...
    @classmethod
    def new(cls) -> ColorSelection: ...
    def reset(self) -> None: ...
    def set_color(self, color: Gegl.Color) -> None: ...
    def set_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_format(self, format: Babl.Object) -> None: ...
    def set_old_color(self, color: Gegl.Color) -> None: ...
    def set_show_alpha(self, show_alpha: bool) -> None: ...
    def set_simulation(self, profile: Gimp.ColorProfile, intent: Gimp._ColorRenderingIntentValueType, bpc: bool) -> None: ...
class ColorSelectionClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorSelectionClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class ColorSelector(Gtk.Box):
    """
    :Constructors:

    ::

        ColorSelector(**properties)

    Object GimpColorSelector

    Signals from GimpColorSelector:
      color-changed (GeglColor)
      channel-changed (GimpColorSelectorChannel)
      model-visible-changed (GimpColorSelectorModel, gboolean)
      simulation (gboolean)

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Box: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_channel_changed(self, channel: _ColorSelectorChannelValueType, /) -> None: ...
    def do_color_changed(self, color: Gegl.Color, /) -> None: ...
    def do_model_visible_changed(self, model: _ColorSelectorModelValueType, visible: bool, /) -> None: ...
    def do_set_channel(self, channel: _ColorSelectorChannelValueType, /) -> None: ...
    def do_set_color(self, color: Gegl.Color, /) -> None: ...
    def do_set_config(self, config: Gimp.ColorConfig, /) -> None: ...
    def do_set_format(self, format: Babl.Object, /) -> None: ...
    def do_set_model_visible(self, model: _ColorSelectorModelValueType, visible: bool, /) -> None: ...
    def do_set_show_alpha(self, show_alpha: bool, /) -> None: ...
    def do_set_simulation(self, profile: Gimp.ColorProfile, intent: Gimp._ColorRenderingIntentValueType, bpc: bool, /) -> None: ...
    def do_set_toggles_sensitive(self, sensitive: bool, /) -> None: ...
    def do_set_toggles_visible(self, visible: bool, /) -> None: ...
    def do_simulation(self, enabled: bool, /) -> None: ...
    def enable_simulation(self, enabled: bool) -> bool: ...
    def get_channel(self) -> ColorSelectorChannel: ...
    def get_color(self) -> Gegl.Color: ...
    def get_model_visible(self, model: _ColorSelectorModelValueType) -> bool: ...
    def get_show_alpha(self) -> bool: ...
    def get_simulation(self, profile: Gimp.ColorProfile, intent: Gimp._ColorRenderingIntentValueType, bpc: bool) -> bool: ...
    def get_toggles_sensitive(self) -> bool: ...
    def get_toggles_visible(self) -> bool: ...
    def set_channel(self, channel: _ColorSelectorChannelValueType) -> None: ...
    def set_color(self, color: Gegl.Color) -> None: ...
    def set_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_format(self, format: Babl.Object) -> None: ...
    def set_model_visible(self, model: _ColorSelectorModelValueType, visible: bool) -> None: ...
    def set_show_alpha(self, show_alpha: bool) -> None: ...
    def set_simulation(self, profile: Gimp.ColorProfile, intent: Gimp._ColorRenderingIntentValueType, bpc: bool) -> None: ...
    def set_toggles_sensitive(self, sensitive: bool) -> None: ...
    def set_toggles_visible(self, visible: bool) -> None: ...
class ColorSelectorClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorSelectorClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
    @property
    def name(self) -> str: ...
    @property
    def help_id(self) -> str: ...
    @property
    def icon_name(self) -> str: ...
    @property
    def set_toggles_visible(self) -> Callable[[ColorSelector, bool], None]: ...
    @property
    def set_toggles_sensitive(self) -> Callable[[ColorSelector, bool], None]: ...
    @property
    def set_show_alpha(self) -> Callable[[ColorSelector, bool], None]: ...
    @property
    def set_color(self) -> Callable[[ColorSelector, Gegl.Color], None]: ...
    @property
    def set_channel(self) -> Callable[[ColorSelector, _ColorSelectorChannelValueType], None]: ...
    @property
    def set_model_visible(self) -> Callable[[ColorSelector, _ColorSelectorModelValueType, bool], None]: ...
    @property
    def set_config(self) -> Callable[[ColorSelector, Gimp.ColorConfig], None]: ...
    @property
    def set_format(self) -> Callable[[ColorSelector, Babl.Object], None]: ...
    @property
    def set_simulation(self) -> Callable[[ColorSelector, Gimp.ColorProfile, Gimp._ColorRenderingIntentValueType, bool], None]: ...
    @property
    def color_changed(self) -> Callable[[ColorSelector, Gegl.Color], None]: ...
    @property
    def channel_changed(self) -> Callable[[ColorSelector, _ColorSelectorChannelValueType], None]: ...
    @property
    def model_visible_changed(self) -> Callable[[ColorSelector, _ColorSelectorModelValueType, bool], None]: ...
    @property
    def simulation(self) -> Callable[[ColorSelector, bool], None]: ...
class Controller(_gi.Struct): ...
class Dialog(Gtk.Dialog):
    """
    :Constructors:

    ::

        Dialog(**properties)

    Object GimpDialog

    Properties from GimpDialog:
      help-func -> gpointer: Help Func
        The help function to call when F1 is hit
      help-id -> gchararray: Help ID
        The help ID to pass to help-func
      parent -> GtkWidget: Parent
        The dialog's parent widget

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Dialog.Props):
        @property
        def help_func(self) -> int: ...
        help_id: str | None
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Dialog: ...
    def __init__(self, *, help_func: int | Any | None = ..., help_id: str | None = ..., parent: Gtk.Widget | None = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def add_button(self, button_text: str, response_id: int) -> Gtk.Widget: ...
    def get_native_handle(self) -> GLib.Bytes: ...
    def run(self) -> int: ...
    def set_alternative_button_order_from_array(self, order: Sequence[int]) -> None: ...
class DialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        DialogClass()
    """
    @property
    def parent_class(self) -> Gtk.DialogClass: ...
class DrawableChooser(Gtk.Box):
    """
    :Constructors:

    ::

        DrawableChooser(**properties)
        new(title:str=None, label:str=None, drawable_type:GType, drawable:Gimp.Drawable=None) -> Gtk.Widget

    Object GimpDrawableChooser

    Properties from GimpDrawableChooser:
      title -> gchararray: Title
        The title to be used for the drawable selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      drawable -> GimpDrawable: Drawable
        The currently selected drawable
      drawable-type -> GType: Allowed drawable Type
        The GType of the drawable property

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        drawable: Gimp.Drawable
        @property
        def drawable_type(self) -> type[Any]: ...
        @property
        def label(self) -> str: ...
        @property
        def title(self) -> str | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, drawable: Gimp.Drawable = ..., drawable_type: type[Any] = ..., label: str | None = ..., title: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_drawable(self) -> Gimp.Drawable: ...
    def get_label(self) -> Gtk.Widget: ...
    @classmethod
    def new(cls, title: str | None, label: str | None, drawable_type: type[Any], drawable: Gimp.Drawable | None = None) -> DrawableChooser: ...
    def set_drawable(self, drawable: Gimp.Drawable) -> None: ...
class DrawableChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        DrawableChooserClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class DrawableComboBox(IntComboBox):
    """
    :Constructors:

    ::

        DrawableComboBox(**properties)
        new(constraint:GimpUi.ItemConstraintFunc=None) -> Gtk.Widget

    Object GimpDrawableComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, constraint: Callable[[Gimp.Image, Gimp.Item, Unpack[_DataTs]], bool] | None = None, *data: Unpack[_DataTs]) -> DrawableComboBox: ...
class DrawablePreview(ScrolledPreview):
    """
    :Constructors:

    ::

        DrawablePreview(**properties)
        new_from_drawable(drawable:Gimp.Drawable) -> Gtk.Widget

    Object GimpDrawablePreview

    Properties from GimpDrawablePreview:
      drawable -> GimpDrawable: Drawable
        The drawable this preview is attached to

    Signals from GimpPreview:
      invalidated ()

    Properties from GimpPreview:
      update -> gboolean: Update
        Whether the preview should update automatically

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ScrolledPreview.Props):
        @property
        def drawable(self) -> Gimp.Drawable: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, drawable: Gimp.Drawable | None = ..., orientation: Gtk._OrientationValueType = ..., update: bool = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_drawable(self) -> Gimp.Drawable: ...
    @classmethod
    def new_from_drawable(cls, drawable: Gimp.Drawable) -> DrawablePreview: ...
class DrawablePreviewClass(_gi.Struct):
    """
    :Constructors:

    ::

        DrawablePreviewClass()
    """
    @property
    def parent_class(self) -> ScrolledPreviewClass: ...
class EnumComboBox(IntComboBox):
    """
    :Constructors:

    ::

        EnumComboBox(**properties)
        new(enum_type:GType) -> Gtk.Widget
        new_with_model(enum_store:GimpUi.EnumStore) -> Gtk.Widget

    Object GimpEnumComboBox

    Properties from GimpEnumComboBox:
      model -> GimpEnumStore: Model
        The enum store used by this combo box

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        model: EnumStore | None
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> IntComboBox: ...
    def __init__(self, *, model: EnumStore | None = ..., editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, enum_type: type[Any]) -> EnumComboBox: ...
    @classmethod
    def new_with_model(cls, enum_store: EnumStore) -> EnumComboBox: ...
    def set_icon_prefix(self, icon_prefix: str) -> None: ...
class EnumComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        EnumComboBoxClass()
    """
    @property
    def parent_class(self) -> IntComboBoxClass: ...
class EnumLabel(Gtk.Label):
    """
    :Constructors:

    ::

        EnumLabel(**properties)
        new(enum_type:GType, value:int) -> Gtk.Widget

    Object GimpEnumLabel

    Properties from GimpEnumLabel:
      enum-type -> GType: Enum Type
        The type of the displayed enum
      enum-value -> gint: Enum Value
        The enum value to display

    Signals from GtkLabel:
      populate-popup (GtkMenu)
      move-cursor (GtkMovementStep, gint, gboolean)
      copy-clipboard ()
      activate-current-link ()
      activate-link (gchararray) -> gboolean

    Properties from GtkLabel:
      label -> gchararray: Label
        The text of the label
      attributes -> PangoAttrList: Attributes
        A list of style attributes to apply to the text of the label
      use-markup -> gboolean: Use markup
        The text of the label includes XML markup. See pango_parse_markup()
      use-underline -> gboolean: Use underline
        If set, an underline in the text indicates the next character should be used for the mnemonic accelerator key
      justify -> GtkJustification: Justification
        The alignment of the lines in the text of the label relative to each other. This does NOT affect the alignment of the label within its allocation. See GtkLabel:xalign for that
      pattern -> gchararray: Pattern
        A string with _ characters in positions correspond to characters in the text to underline
      wrap -> gboolean: Line wrap
        If set, wrap lines if the text becomes too wide
      wrap-mode -> PangoWrapMode: Line wrap mode
        If wrap is set, controls how linewrapping is done
      selectable -> gboolean: Selectable
        Whether the label text can be selected with the mouse
      mnemonic-keyval -> guint: Mnemonic key
        The mnemonic accelerator key for this label
      mnemonic-widget -> GtkWidget: Mnemonic widget
        The widget to be activated when the label's mnemonic key is pressed
      cursor-position -> gint: Cursor Position
        The current position of the insertion cursor in chars
      selection-bound -> gint: Selection Bound
        The position of the opposite end of the selection from the cursor in chars
      ellipsize -> PangoEllipsizeMode: Ellipsize
        The preferred place to ellipsize the string, if the label does not have enough room to display the entire string
      width-chars -> gint: Width In Characters
        The desired width of the label, in characters
      single-line-mode -> gboolean: Single Line Mode
        Whether the label is in single line mode
      angle -> gdouble: Angle
        Angle at which the label is rotated
      max-width-chars -> gint: Maximum Width In Characters
        The desired maximum width of the label, in characters
      track-visited-links -> gboolean: Track visited links
        Whether visited links should be tracked
      lines -> gint: Number of lines
        The desired number of lines, when ellipsizing a wrapping label
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      yalign -> gfloat: Y align
        The vertical alignment, from 0 (top) to 1 (bottom)

    Properties from GtkMisc:
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      yalign -> gfloat: Y align
        The vertical alignment, from 0 (top) to 1 (bottom)
      xpad -> gint: X pad
        The amount of space to add on the left and right of the widget, in pixels
      ypad -> gint: Y pad
        The amount of space to add on the top and bottom of the widget, in pixels

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Label.Props):
        @property
        def enum_type(self) -> type[Any]: ...
        @property
        def enum_value(self) -> Never: ...
        @enum_value.setter
        def enum_value(self, value: int) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, enum_type: type[Any] = ..., enum_value: int = ..., angle: float = ..., attributes: Pango.AttrList | None = ..., ellipsize: Pango._EllipsizeModeValueType = ..., justify: Gtk._JustificationValueType = ..., label: str = ..., lines: int = ..., max_width_chars: int = ..., mnemonic_widget: Gtk.Widget | None = ..., pattern: str = ..., selectable: bool = ..., single_line_mode: bool = ..., track_visited_links: bool = ..., use_markup: bool = ..., use_underline: bool = ..., width_chars: int = ..., wrap: bool = ..., wrap_mode: Pango._WrapModeValueType = ..., xalign: float = ..., yalign: float = ..., xpad: int = ..., ypad: int = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, enum_type: type[Any], value: int) -> EnumLabel: ...
    def set_value(self, value: int) -> None: ...
class EnumLabelClass(_gi.Struct):
    """
    :Constructors:

    ::

        EnumLabelClass()
    """
    @property
    def parent_class(self) -> Gtk.ScaleClass: ...
class EnumStore(IntStore):
    """
    :Constructors:

    ::

        EnumStore(**properties)
        new(enum_type:GType) -> Gtk.ListStore
        new_with_range(enum_type:GType, minimum:int, maximum:int) -> Gtk.ListStore

    Object GimpEnumStore

    Properties from GimpEnumStore:
      enum-type -> GType: Enum Type
        The type of the enum

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Properties from GimpIntStore:
      user-data-type -> GType: User Data Type
        The GType of the user_data column

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntStore.Props):
        @property
        def enum_type(self) -> type[Any]: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, enum_type: type[Any] = ..., user_data_type: type[Any] = ...) -> None: ...
    @classmethod
    def new(cls, enum_type: type[Any]) -> EnumStore: ...
    @classmethod
    def new_with_range(cls, enum_type: type[Any], minimum: int, maximum: int) -> EnumStore: ...
    def set_icon_prefix(self, icon_prefix: str) -> None: ...
class EnumStoreClass(_gi.Struct):
    """
    :Constructors:

    ::

        EnumStoreClass()
    """
    @property
    def parent_class(self) -> IntStoreClass: ...
class ExportProcedureDialog(ProcedureDialog):
    """
    :Constructors:

    ::

        ExportProcedureDialog(**properties)
        new(procedure:Gimp.ExportProcedure, config:Gimp.ProcedureConfig, image:Gimp.Image) -> Gtk.Widget

    Object GimpExportProcedureDialog

    Properties from GimpProcedureDialog:
      procedure -> GimpProcedure: Procedure
        The GimpProcedure this dialog is used with
      config -> GimpProcedureConfig: Config
        The GimpProcedureConfig this dialog is editing

    Properties from GimpDialog:
      help-func -> gpointer: Help Func
        The help function to call when F1 is hit
      help-id -> gchararray: Help ID
        The help ID to pass to help-func
      parent -> GtkWidget: Parent
        The dialog's parent widget

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    def __init__(self, *, config: Gimp.ProcedureConfig | None = ..., procedure: Gimp.Procedure | None = ..., help_func: int | Any | None = ..., help_id: str | None = ..., parent: Gtk.Widget | None = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def add_metadata(self, property: str) -> None: ...
    @classmethod
    def new(cls, procedure: Gimp.ExportProcedure, config: Gimp.ProcedureConfig, image: Gimp.Image) -> ExportProcedureDialog: ...
class ExportProcedureDialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        ExportProcedureDialogClass()
    """
    @property
    def parent_class(self) -> ProcedureDialogClass: ...
class FileChooser(Gtk.Box):
    """
    :Constructors:

    ::

        FileChooser(**properties)
        new(action:Gimp.FileChooserAction, label:str=None, title:str=None, file:Gio.File=None) -> Gtk.Widget

    Object GimpFileChooser

    Properties from GimpFileChooser:
      action -> GimpFileChooserAction: Action
        The action determining the chooser UI
      label -> gchararray: Label
        The label to be used next to the button
      title -> gchararray: Title
        The title to be used for the file selection popup dialog and as placeholder text in file entry.
      file -> GFile: File
        The currently selected file

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def action(self) -> Gimp.FileChooserAction: ...
        @action.setter
        def action(self, value: Gimp._FileChooserActionValueType) -> None: ...
        file: Gio.File
        label: str | None
        title: str | None
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, action: Gimp._FileChooserActionValueType = ..., file: Gio.File = ..., label: str | None = ..., title: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_action(self) -> Gimp.FileChooserAction: ...
    def get_file(self) -> Gio.File: ...
    def get_label(self) -> str | None: ...
    def get_label_widget(self) -> Gtk.Widget: ...
    def get_title(self) -> str | None: ...
    @classmethod
    def new(cls, action: Gimp._FileChooserActionValueType, label: str | None = None, title: str | None = None, file: Gio.File | None = None) -> FileChooser: ...
    def set_action(self, action: Gimp._FileChooserActionValueType) -> None: ...
    def set_file(self, file: Gio.File) -> None: ...
    def set_label(self, text: str | None = None) -> None: ...
    def set_title(self, text: str | None = None) -> None: ...
class FileChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        FileChooserClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class FileEntry(_gi.Struct): ...
class FontChooser(ResourceChooser):
    """
    :Constructors:

    ::

        FontChooser(**properties)
        new(title:str=None, label:str=None, font:Gimp.Font=None) -> Gtk.Widget

    Object GimpFontChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ResourceChooser.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, font: Gimp.Font | None = None) -> FontChooser: ...
class FontChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        FontChooserClass()
    """
    @property
    def parent_class(self) -> ResourceChooserClass: ...
class Frame(Gtk.Frame):
    """
    :Constructors:

    ::

        Frame(**properties)
        new(label:str=None) -> Gtk.Widget

    Object GimpFrame

    Properties from GtkFrame:
      label -> gchararray: Label
        Text of the frame's label
      label-xalign -> gfloat: Label xalign
        The horizontal alignment of the label
      label-yalign -> gfloat: Label yalign
        The vertical alignment of the label
      shadow-type -> GtkShadowType: Frame shadow
        Appearance of the frame border
      label-widget -> GtkWidget: Label widget
        A widget to display in place of the usual frame label

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @property
    def parent_instance(self) -> Gtk.Frame: ...
    def __init__(self, *, label: str | None = ..., label_widget: Gtk.Widget | None = ..., label_xalign: float = ..., label_yalign: float = ..., shadow_type: Gtk._ShadowTypeValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, label: str | None = None) -> Frame: ...
class FrameClass(_gi.Struct):
    """
    :Constructors:

    ::

        FrameClass()
    """
    @property
    def parent_class(self) -> Gtk.FrameClass: ...
class GradientChooser(ResourceChooser):
    """
    :Constructors:

    ::

        GradientChooser(**properties)
        new(title:str=None, label:str=None, gradient:Gimp.Gradient=None) -> Gtk.Widget

    Object GimpGradientChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ResourceChooser.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, gradient: Gimp.Gradient | None = None) -> GradientChooser: ...
class GradientChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        GradientChooserClass()
    """
    @property
    def parent_class(self) -> ResourceChooserClass: ...
class HintBox(Gtk.Box):
    """
    :Constructors:

    ::

        HintBox(**properties)
        new(hint:str) -> Gtk.Widget

    Object GimpHintBox

    Properties from GimpHintBox:
      icon-name -> gchararray: Icon Name
        The icon to show next to the hint
      hint -> gchararray: Hint
        The hint to display

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def hint(self) -> str | None: ...
        @property
        def icon_name(self) -> str | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, hint: str | None = ..., icon_name: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, hint: str) -> HintBox: ...
class HintBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        HintBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class ImageChooser(Gtk.Box):
    """
    :Constructors:

    ::

        ImageChooser(**properties)
        new(title:str=None, label:str=None, image:Gimp.Image=None) -> Gtk.Widget

    Object GimpImageChooser

    Properties from GimpImageChooser:
      title -> gchararray: Title
        The title to be used for the image selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      image -> GimpImage: Image
        The currently selected image

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        image: Gimp.Image
        @property
        def label(self) -> str: ...
        @property
        def title(self) -> str | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, image: Gimp.Image = ..., label: str | None = ..., title: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_image(self) -> Gimp.Image: ...
    def get_label(self) -> Gtk.Widget: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, image: Gimp.Image | None = None) -> ImageChooser: ...
    def set_image(self, image: Gimp.Image) -> None: ...
class ImageChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        ImageChooserClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class ImageComboBox(IntComboBox):
    """
    :Constructors:

    ::

        ImageComboBox(**properties)
        new(constraint:GimpUi.ImageConstraintFunc=None) -> Gtk.Widget

    Object GimpImageComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, constraint: Callable[[Gimp.Image, Unpack[_DataTs]], bool] | None = None, *data: Unpack[_DataTs]) -> ImageComboBox: ...
class ImageComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        ImageComboBoxClass()
    """
    @property
    def parent_class(self) -> IntComboBoxClass: ...
class IntComboBox(Gtk.ComboBox):
    """
    :Constructors:

    ::

        IntComboBox(**properties)
        new(labels:list) -> Gtk.Widget

    Object GimpIntComboBox

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ComboBox.Props):
        @property
        def ellipsize(self) -> Pango.EllipsizeMode: ...
        @ellipsize.setter
        def ellipsize(self, value: Pango._EllipsizeModeValueType) -> None: ...
        label: str
        @property
        def layout(self) -> IntComboBoxLayout: ...
        @layout.setter
        def layout(self, value: _IntComboBoxLayoutValueType) -> None: ...
        value: int
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.ComboBox: ...
    def __init__(self, *, ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., editing_canceled: bool = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def connect(self, value: int, callback: Callable[[], None], *data: Unpack[_DataTs]) -> int: ...
    def get_active(self) -> tuple[bool, int]: ...
    def get_active_user_data(self) -> tuple[bool, int]: ...
    def get_label(self) -> str: ...
    def get_layout(self) -> IntComboBoxLayout: ...
    @classmethod
    def new(cls, labels: Sequence[str]) -> IntComboBox: ...
    def set_active(self, value: int) -> bool: ...
    def set_active_by_user_data(self, user_data: int | Any | None = None) -> bool: ...
    def set_label(self, label: str) -> None: ...
    def set_layout(self, layout: _IntComboBoxLayoutValueType) -> None: ...
    def set_sensitivity(self, func: Callable[[int, Unpack[_DataTs]], bool], *data: Unpack[_DataTs]) -> None: ...
class IntComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        IntComboBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.ComboBoxClass: ...
class IntRadioFrame(Frame):
    """
    :Constructors:

    ::

        IntRadioFrame(**properties)
        new(labels:list) -> Gtk.Widget
        new_from_store(title:str, store:GimpUi.IntStore) -> Gtk.Widget

    Object GimpIntRadioFrame

    Properties from GimpIntRadioFrame:
      value -> gint: Value
        Value of active item
      store -> GimpIntStore: GimpRadioFrame int store
        The int store for the radio frame

    Properties from GtkFrame:
      label -> gchararray: Label
        Text of the frame's label
      label-xalign -> gfloat: Label xalign
        The horizontal alignment of the label
      label-yalign -> gfloat: Label yalign
        The vertical alignment of the label
      shadow-type -> GtkShadowType: Frame shadow
        Appearance of the frame border
      label-widget -> GtkWidget: Label widget
        A widget to display in place of the usual frame label

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Frame.Props):
        store: IntStore | None
        value: int
    @property
    def props(self) -> Props: ...
    def __init__(self, *, store: IntStore | None = ..., value: int = ..., label: str | None = ..., label_widget: Gtk.Widget | None = ..., label_xalign: float = ..., label_yalign: float = ..., shadow_type: Gtk._ShadowTypeValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_active(self) -> int: ...
    def get_active_user_data(self) -> tuple[bool, int]: ...
    @classmethod
    def new(cls, labels: Sequence[str]) -> IntRadioFrame: ...
    @classmethod
    def new_from_store(cls, title: str, store: IntStore) -> IntRadioFrame: ...
    def set_active(self, value: int) -> bool: ...
    def set_active_by_user_data(self, user_data: int | Any | None = None) -> bool: ...
    def set_sensitivity(self, func: Callable[[int, Any | None, int, Unpack[_DataTs]], bool], *data: Unpack[_DataTs]) -> None: ...
    def set_title(self, title: str, with_mnemonic: bool) -> None: ...
class IntRadioFrameClass(_gi.Struct):
    """
    :Constructors:

    ::

        IntRadioFrameClass()
    """
    @property
    def parent_class(self) -> FrameClass: ...
class IntStore(Gtk.ListStore):
    """
    :Constructors:

    ::

        IntStore(**properties)
        new(labels:list) -> Gtk.ListStore

    Object GimpIntStore

    Properties from GimpIntStore:
      user-data-type -> GType: User Data Type
        The GType of the user_data column

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GtkTreeSortable:
      sort-column-changed ()

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ListStore.Props):
        @property
        def user_data_type(self) -> type[Any]: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.ListStore: ...
    def __init__(self, *, user_data_type: type[Any] = ...) -> None: ...
    @staticmethod
    def lookup_by_user_data(model: Gtk.TreeModel, user_data: int | Any | None = None) -> tuple[bool, Gtk.TreeIter]: ...
    @staticmethod
    def lookup_by_value(model: Gtk.TreeModel, value: int) -> tuple[bool, Gtk.TreeIter]: ...
    @classmethod
    def new(cls, labels: Sequence[str]) -> IntStore: ...
class IntStoreClass(_gi.Struct):
    """
    :Constructors:

    ::

        IntStoreClass()
    """
    @property
    def parent_class(self) -> Gtk.ListStoreClass: ...
class ItemChooser(Gtk.Box):
    """
    :Constructors:

    ::

        ItemChooser(**properties)
        new(title:str=None, label:str=None, item_type:GType, item:Gimp.Item=None) -> Gtk.Widget

    Object GimpItemChooser

    Properties from GimpItemChooser:
      title -> gchararray: Title
        The title to be used for the item selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      item -> GimpItem: Item
        The currently selected item
      item-type -> GType: Allowed item Type
        The GType of the item property

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        item: Gimp.Item
        @property
        def item_type(self) -> type[Any]: ...
        @property
        def label(self) -> str: ...
        @property
        def title(self) -> str | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, item: Gimp.Item = ..., item_type: type[Any] = ..., label: str | None = ..., title: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_item(self) -> Gimp.Item: ...
    def get_label(self) -> Gtk.Widget: ...
    @classmethod
    def new(cls, title: str | None, label: str | None, item_type: type[Any], item: Gimp.Item | None = None) -> ItemChooser: ...
    def set_item(self, item: Gimp.Item) -> None: ...
class ItemChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        ItemChooserClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class LabelColor(Labeled):
    """
    :Constructors:

    ::

        LabelColor(**properties)
        new(label:str, color:Gegl.Color, editable:bool) -> Gtk.Widget

    Object GimpLabelColor

    Signals from GimpLabelColor:
      value-changed ()

    Properties from GimpLabelColor:
      value -> GeglColor: Color
        The displayed color
      editable -> gboolean: Whether the color can be edited
        Whether the color can be edited

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Labeled.Props):
        editable: bool
        value: Gegl.Color
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editable: bool = ..., value: Gegl.Color = ..., orientation: Gtk._OrientationValueType = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_color_widget(self) -> Gtk.Widget: ...
    def get_value(self) -> Gegl.Color: ...
    def is_editable(self) -> bool: ...
    @classmethod
    def new(cls, label: str, color: Gegl.Color, editable: bool) -> LabelColor: ...
    def set_editable(self, editable: bool) -> None: ...
    def set_value(self, value: Gegl.Color) -> None: ...
class LabelColorClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabelColorClass()
    """
    @property
    def parent_class(self) -> LabeledClass: ...
class LabelEntry(Labeled):
    """
    :Constructors:

    ::

        LabelEntry(**properties)
        new(label:str) -> Gtk.Widget

    Object GimpLabelEntry

    Signals from GimpLabelEntry:
      value-changed ()

    Properties from GimpLabelEntry:
      value -> gchararray: Entry text
        The text in the entry

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Labeled.Props):
        value: str
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, value: str = ..., orientation: Gtk._OrientationValueType = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_entry(self) -> Gtk.Widget: ...
    def get_value(self) -> str: ...
    @classmethod
    def new(cls, label: str) -> LabelEntry: ...
    def set_value(self, value: str) -> None: ...
class LabelEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabelEntryClass()
    """
    @property
    def parent_class(self) -> LabeledClass: ...
class LabelIntWidget(Labeled):
    """
    :Constructors:

    ::

        LabelIntWidget(**properties)
        new(text:str, widget:Gtk.Widget) -> Gtk.Widget

    Object GimpLabelIntWidget

    Signals from GimpLabelIntWidget:
      value-changed ()

    Properties from GimpLabelIntWidget:
      value -> gint: value
        Current value
      widget -> GtkWidget: widget
        Integer widget

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Labeled.Props):
        value: int
        @property
        def widget(self) -> Gtk.Widget: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, value: int = ..., widget: Gtk.Widget | None = ..., orientation: Gtk._OrientationValueType = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_widget(self) -> Gtk.Widget: ...
    @classmethod
    def new(cls, text: str, widget: Gtk.Widget) -> LabelIntWidget: ...
class LabelIntWidgetClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabelIntWidgetClass()
    """
    @property
    def parent_class(self) -> LabeledClass: ...
class LabelSpin(Labeled):
    """
    :Constructors:

    ::

        LabelSpin(**properties)
        new(text:str, value:float, lower:float, upper:float, digits:int) -> Gtk.Widget

    Object GimpLabelSpin

    Signals from GimpLabelSpin:
      value-changed ()

    Properties from GimpLabelSpin:
      value -> gdouble: value
        Current value
      lower -> gdouble: lower
        Minimum value
      upper -> gdouble: upper
        Max value
      digits -> gint: digits
        The number of decimal places to display

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Labeled.Props):
        digits: int
        lower: float
        upper: float
        value: float
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Labeled: ...
    def __init__(self, *, digits: int = ..., lower: float = ..., upper: float = ..., value: float = ..., orientation: Gtk._OrientationValueType = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_value_changed(self) -> None: ...
    def get_spin_button(self) -> Gtk.Widget: ...
    def get_value(self) -> float: ...
    @classmethod
    def new(cls, text: str, value: float, lower: float, upper: float, digits: int) -> LabelSpin: ...
    def set_digits(self, digits: int) -> None: ...
    def set_increments(self, step: float, page: float) -> None: ...
    def set_value(self, value: float) -> None: ...
class LabelSpinClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabelSpinClass()
    """
    @property
    def parent_class(self) -> LabeledClass: ...
    @property
    def value_changed(self) -> Callable[[LabelSpin], None]: ...
class LabelStringWidget(Labeled):
    """
    :Constructors:

    ::

        LabelStringWidget(**properties)
        new(text:str, widget:Gtk.Widget) -> Gtk.Widget

    Object GimpLabelStringWidget

    Signals from GimpLabelStringWidget:
      value-changed ()

    Properties from GimpLabelStringWidget:
      value -> gchararray: value
        Current value
      widget -> GtkWidget: widget
        String widget

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Labeled.Props):
        value: str | None
        @property
        def widget(self) -> Gtk.Widget: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, value: str | None = ..., widget: Gtk.Widget | None = ..., orientation: Gtk._OrientationValueType = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_widget(self) -> Gtk.Widget: ...
    @classmethod
    def new(cls, text: str, widget: Gtk.Widget) -> LabelStringWidget: ...
class LabelStringWidgetClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabelStringWidgetClass()
    """
    @property
    def parent_class(self) -> LabeledClass: ...
class Labeled(Gtk.Grid):
    """
    :Constructors:

    ::

        Labeled(**properties)

    Object GimpLabeled

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Grid.Props):
        @property
        def label(self) -> str: ...
        @label.setter
        def label(self, value: str | None) -> None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Grid: ...
    def __init__(self, *, label: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_mnemonic_widget_changed(self, widget: Gtk.Widget, /) -> None: ...
    def get_label(self) -> Gtk.Label: ...
    def get_text(self) -> str: ...
    def set_text(self, text: str) -> None: ...
class LabeledClass(_gi.Struct):
    """
    :Constructors:

    ::

        LabeledClass()
    """
    @property
    def parent_class(self) -> Gtk.GridClass: ...
    @property
    def mnemonic_widget_changed(self) -> Callable[[Labeled, Gtk.Widget], None]: ...
    @property
    def populate(self) -> int: ...
class LayerComboBox(IntComboBox):
    """
    :Constructors:

    ::

        LayerComboBox(**properties)
        new(constraint:GimpUi.ItemConstraintFunc=None) -> Gtk.Widget

    Object GimpLayerComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, constraint: Callable[[Gimp.Image, Gimp.Item, Unpack[_DataTs]], bool] | None = None, *data: Unpack[_DataTs]) -> LayerComboBox: ...
class MemsizeEntry(Gtk.Box):
    """
    :Constructors:

    ::

        MemsizeEntry(**properties)
        new(value:int, lower:int, upper:int) -> Gtk.Widget

    Object GimpMemsizeEntry

    Signals from GimpMemsizeEntry:
      value-changed ()

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_spinbutton(self) -> Gtk.SpinButton: ...
    def get_value(self) -> int: ...
    @classmethod
    def new(cls, value: int, lower: int, upper: int) -> MemsizeEntry: ...
    def set_value(self, value: int) -> None: ...
class MemsizeEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        MemsizeEntryClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class NumberPairEntry(Gtk.Entry):
    """
    :Constructors:

    ::

        NumberPairEntry(**properties)
        new(separators:str, allow_simplification:bool, min_valid_value:float, max_valid_value:float) -> Gtk.Widget

    Object GimpNumberPairEntry

    Signals from GimpNumberPairEntry:
      numbers-changed ()
      ratio-changed ()

    Properties from GimpNumberPairEntry:
      left-number -> gdouble: Left number
        The left number
      right-number -> gdouble: Right number
        The right number
      default-left-number -> gdouble: Default left number
        The default left number
      default-right-number -> gdouble: Default right number
        The default right number
      user-override -> gboolean: User override
        Whether the widget is in 'user override' mode
      separators -> gchararray: Separators
        A string of valid separators
      default-text -> gchararray: Default text
        String to show when in automatic mode
      allow-simplification -> gboolean: Allow simplification
        Whether to allow simplification
      min-valid-value -> gdouble: Min valid value
        Minimum value valid when parsing input
      max-valid-value -> gdouble: Max valid value
        Maximum value valid when parsing input
      ratio -> gdouble: Ratio
        The value as ratio
      aspect -> GimpAspectType: Aspect
        The value as aspect

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkEntry:
      activate ()
      populate-popup (GtkWidget)
      move-cursor (GtkMovementStep, gint, gboolean)
      insert-at-cursor (gchararray)
      delete-from-cursor (GtkDeleteType, gint)
      backspace ()
      cut-clipboard ()
      copy-clipboard ()
      paste-clipboard ()
      toggle-overwrite ()
      toggle-direction ()
      icon-press (GtkEntryIconPosition, GdkEvent)
      icon-release (GtkEntryIconPosition, GdkEvent)
      preedit-changed (gchararray)
      insert-emoji ()

    Properties from GtkEntry:
      buffer -> GtkEntryBuffer: Text Buffer
        Text buffer object which actually stores entry text
      cursor-position -> gint: Cursor Position
        The current position of the insertion cursor in chars
      selection-bound -> gint: Selection Bound
        The position of the opposite end of the selection from the cursor in chars
      editable -> gboolean: Editable
        Whether the entry contents can be edited
      max-length -> gint: Maximum length
        Maximum number of characters for this entry. Zero if no maximum
      visibility -> gboolean: Visibility
        FALSE displays the "invisible char" instead of the actual text (password mode)
      has-frame -> gboolean: Has Frame
        FALSE removes outside bevel from entry
      inner-border -> GtkBorder: Inner Border
        Border between text and frame. Overrides the inner-border style property
      invisible-char -> guint: Invisible character
        The character to use when masking entry contents (in "password mode")
      activates-default -> gboolean: Activates default
        Whether to activate the default widget (such as the default button in a dialog) when Enter is pressed
      width-chars -> gint: Width in chars
        Number of characters to leave space for in the entry
      max-width-chars -> gint: Maximum width in characters
        The desired maximum width of the entry, in characters
      scroll-offset -> gint: Scroll offset
        Number of pixels of the entry scrolled off the screen to the left
      text -> gchararray: Text
        The contents of the entry
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      truncate-multiline -> gboolean: Truncate multiline
        Whether to truncate multiline pastes to one line.
      shadow-type -> GtkShadowType: Shadow type
        Which kind of shadow to draw around the entry when has-frame is set
      overwrite-mode -> gboolean: Overwrite mode
        Whether new text overwrites existing text
      text-length -> guint: Text length
        Length of the text currently in the entry
      invisible-char-set -> gboolean: Invisible character set
        Whether the invisible character has been set
      caps-lock-warning -> gboolean: Caps Lock warning
        Whether password entries will show a warning when Caps Lock is on
      progress-fraction -> gdouble: Progress Fraction
        The current fraction of the task that's been completed
      progress-pulse-step -> gdouble: Progress Pulse Step
        The fraction of total entry width to move the progress bouncing block for each call to gtk_entry_progress_pulse()
      primary-icon-pixbuf -> GdkPixbuf: Primary pixbuf
        Primary pixbuf for the entry
      secondary-icon-pixbuf -> GdkPixbuf: Secondary pixbuf
        Secondary pixbuf for the entry
      primary-icon-stock -> gchararray: Primary stock ID
        Stock ID for primary icon
      secondary-icon-stock -> gchararray: Secondary stock ID
        Stock ID for secondary icon
      primary-icon-name -> gchararray: Primary icon name
        Icon name for primary icon
      secondary-icon-name -> gchararray: Secondary icon name
        Icon name for secondary icon
      primary-icon-gicon -> GIcon: Primary GIcon
        GIcon for primary icon
      secondary-icon-gicon -> GIcon: Secondary GIcon
        GIcon for secondary icon
      primary-icon-storage-type -> GtkImageType: Primary storage type
        The representation being used for primary icon
      secondary-icon-storage-type -> GtkImageType: Secondary storage type
        The representation being used for secondary icon
      primary-icon-activatable -> gboolean: Primary icon activatable
        Whether the primary icon is activatable
      secondary-icon-activatable -> gboolean: Secondary icon activatable
        Whether the secondary icon is activatable
      primary-icon-sensitive -> gboolean: Primary icon sensitive
        Whether the primary icon is sensitive
      secondary-icon-sensitive -> gboolean: Secondary icon sensitive
        Whether the secondary icon is sensitive
      primary-icon-tooltip-text -> gchararray: Primary icon tooltip text
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-text -> gchararray: Secondary icon tooltip text
        The contents of the tooltip on the secondary icon
      primary-icon-tooltip-markup -> gchararray: Primary icon tooltip markup
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-markup -> gchararray: Secondary icon tooltip markup
        The contents of the tooltip on the secondary icon
      im-module -> gchararray: IM module
        Which IM module should be used
      placeholder-text -> gchararray: Placeholder text
        Show text in the entry when it's empty and unfocused
      completion -> GtkEntryCompletion: Completion
        The auxiliary completion object
      input-purpose -> GtkInputPurpose: Purpose
        Purpose of the text field
      input-hints -> GtkInputHints: hints
        Hints for the text field behaviour
      attributes -> PangoAttrList: Attributes
        A list of style attributes to apply to the text of the label
      populate-all -> gboolean: Populate all
        Whether to emit ::populate-popup for touch popups
      tabs -> PangoTabArray: Tabs
        A list of tabstop locations to apply to the text of the entry
      show-emoji-icon -> gboolean: Emoji icon
        Whether to show an icon for Emoji
      enable-emoji-completion -> gboolean: Enable Emoji completion
        Whether to suggest Emoji replacements

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Entry.Props):
        allow_simplification: bool
        @property
        def aspect(self) -> AspectType: ...
        @aspect.setter
        def aspect(self, value: _AspectTypeValueType) -> None: ...
        default_left_number: float
        default_right_number: float
        @property
        def default_text(self) -> str | None: ...
        @default_text.setter
        def default_text(self, value: str) -> None: ...
        left_number: float
        max_valid_value: float
        min_valid_value: float
        ratio: float
        right_number: float
        @property
        def separators(self) -> str | None: ...
        user_override: bool
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, allow_simplification: bool = ..., aspect: _AspectTypeValueType = ..., default_left_number: float = ..., default_right_number: float = ..., default_text: str = ..., left_number: float = ..., max_valid_value: float = ..., min_valid_value: float = ..., ratio: float = ..., right_number: float = ..., separators: str | None = ..., user_override: bool = ..., editing_canceled: bool = ..., activates_default: bool = ..., attributes: Pango.AttrList = ..., buffer: Gtk.EntryBuffer = ..., caps_lock_warning: bool = ..., completion: Gtk.EntryCompletion | None = ..., editable: bool = ..., enable_emoji_completion: bool = ..., has_frame: bool = ..., im_module: str | None = ..., inner_border: Gtk.Border | None = ..., input_hints: Gtk._InputHintsValueType = ..., input_purpose: Gtk._InputPurposeValueType = ..., invisible_char: int = ..., invisible_char_set: bool = ..., max_length: int = ..., max_width_chars: int = ..., overwrite_mode: bool = ..., placeholder_text: str | None = ..., populate_all: bool = ..., primary_icon_activatable: bool = ..., primary_icon_gicon: Gio.Icon | None = ..., primary_icon_name: str | None = ..., primary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., primary_icon_sensitive: bool = ..., primary_icon_stock: str | None = ..., primary_icon_tooltip_markup: str | None = ..., primary_icon_tooltip_text: str | None = ..., progress_fraction: float = ..., progress_pulse_step: float = ..., secondary_icon_activatable: bool = ..., secondary_icon_gicon: Gio.Icon | None = ..., secondary_icon_name: str | None = ..., secondary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., secondary_icon_sensitive: bool = ..., secondary_icon_stock: str | None = ..., secondary_icon_tooltip_markup: str | None = ..., secondary_icon_tooltip_text: str | None = ..., shadow_type: Gtk._ShadowTypeValueType = ..., show_emoji_icon: bool = ..., tabs: Pango.TabArray = ..., text: str = ..., truncate_multiline: bool = ..., visibility: bool = ..., width_chars: int = ..., xalign: float = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_aspect(self) -> AspectType: ...
    def get_default_text(self) -> str | None: ...
    def get_default_values(self) -> tuple[float, float]: ...
    def get_ratio(self) -> float: ...
    def get_user_override(self) -> bool: ...
    def get_values(self) -> tuple[float, float]: ...
    @classmethod
    def new(cls, separators: str, allow_simplification: bool, min_valid_value: float, max_valid_value: float) -> NumberPairEntry: ...
    def set_aspect(self, aspect: _AspectTypeValueType) -> None: ...
    def set_default_text(self, string: str) -> None: ...
    def set_default_values(self, left: float, right: float) -> None: ...
    def set_ratio(self, ratio: float) -> None: ...
    def set_user_override(self, user_override: bool) -> None: ...
    def set_values(self, left: float, right: float) -> None: ...
class NumberPairEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        NumberPairEntryClass()
    """
    @property
    def parent_class(self) -> Gtk.EntryClass: ...
class OffsetArea(Gtk.DrawingArea):
    """
    :Constructors:

    ::

        OffsetArea(**properties)
        new(orig_width:int, orig_height:int) -> Gtk.Widget

    Object GimpOffsetArea

    Signals from GimpOffsetArea:
      offsets-changed (gint, gint)

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    def __init__(self, *, app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, orig_width: int, orig_height: int) -> OffsetArea: ...
    def set_offsets(self, offset_x: int, offset_y: int) -> None: ...
    def set_pixbuf(self, pixbuf: GdkPixbuf.Pixbuf) -> None: ...
    def set_size(self, width: int, height: int) -> None: ...
class OffsetAreaClass(_gi.Struct):
    """
    :Constructors:

    ::

        OffsetAreaClass()
    """
    @property
    def parent_class(self) -> Gtk.DrawingAreaClass: ...
class PageSelector(Gtk.Box):
    """
    :Constructors:

    ::

        PageSelector(**properties)
        new() -> Gtk.Widget

    Object GimpPageSelector

    Signals from GimpPageSelector:
      activate ()
      selection-changed ()

    Properties from GimpPageSelector:
      n-pages -> gint: N Pages
        The number of pages to open
      target -> GimpPageSelectorTarget: Target
        the target to open to

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        n_pages: int
        @property
        def target(self) -> PageSelectorTarget: ...
        @target.setter
        def target(self, value: _PageSelectorTargetValueType) -> None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, n_pages: int = ..., target: _PageSelectorTargetValueType = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_n_pages(self) -> int: ...
    def get_page_label(self, page_no: int) -> str | None: ...
    def get_page_thumbnail(self, page_no: int) -> GdkPixbuf.Pixbuf | None: ...
    def get_selected_pages(self) -> list[int]: ...
    def get_selected_range(self) -> str: ...
    def get_target(self) -> PageSelectorTarget: ...
    @classmethod
    def new(cls) -> PageSelector: ...
    def page_is_selected(self, page_no: int) -> bool: ...
    def select_all(self) -> None: ...
    def select_page(self, page_no: int) -> None: ...
    def select_range(self, range: str) -> None: ...
    def set_n_pages(self, n_pages: int) -> None: ...
    def set_page_label(self, page_no: int, label: str) -> None: ...
    def set_page_thumbnail(self, page_no: int, thumbnail: GdkPixbuf.Pixbuf) -> None: ...
    def set_target(self, target: _PageSelectorTargetValueType) -> None: ...
    def unselect_all(self) -> None: ...
    def unselect_page(self, page_no: int) -> None: ...
class PageSelectorClass(_gi.Struct):
    """
    :Constructors:

    ::

        PageSelectorClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class PaletteChooser(ResourceChooser):
    """
    :Constructors:

    ::

        PaletteChooser(**properties)
        new(title:str=None, label:str=None, palette:Gimp.Palette=None) -> Gtk.Widget

    Object GimpPaletteChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ResourceChooser.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, palette: Gimp.Palette | None = None) -> PaletteChooser: ...
class PaletteChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        PaletteChooserClass()
    """
    @property
    def parent_class(self) -> ResourceChooserClass: ...
class PathComboBox(IntComboBox):
    """
    :Constructors:

    ::

        PathComboBox(**properties)
        new(constraint:GimpUi.ItemConstraintFunc=None) -> Gtk.Widget

    Object GimpPathComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Properties from GimpIntComboBox:
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the used text cell renderer
      label -> gchararray: Label
        An optional label to be displayed
      layout -> GimpIntComboBoxLayout: Layout
        Combo box layout
      value -> gint: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(IntComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., ellipsize: Pango._EllipsizeModeValueType = ..., label: str = ..., layout: _IntComboBoxLayoutValueType = ..., value: int = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, constraint: Callable[[Gimp.Image, Gimp.Item, Unpack[_DataTs]], bool] | None = None, *data: Unpack[_DataTs]) -> PathComboBox: ...
class PathEditor(Gtk.Box):
    """
    :Constructors:

    ::

        PathEditor(**properties)
        new(title:str, path:str=None) -> Gtk.Widget

    Object GimpPathEditor

    Signals from GimpPathEditor:
      writable-changed ()
      path-changed ()

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_dir_writable(self, directory: str) -> bool: ...
    def get_path(self) -> str: ...
    def get_writable_path(self) -> str: ...
    @classmethod
    def new(cls, title: str, path: str | None = None) -> PathEditor: ...
    def set_dir_writable(self, directory: str, writable: bool) -> None: ...
    def set_path(self, path: str) -> None: ...
    def set_writable_path(self, path: str) -> None: ...
class PathEditorClass(_gi.Struct):
    """
    :Constructors:

    ::

        PathEditorClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
class PatternChooser(ResourceChooser):
    """
    :Constructors:

    ::

        PatternChooser(**properties)
        new(title:str=None, label:str=None, pattern:Gimp.Pattern=None) -> Gtk.Widget

    Object GimpPatternChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ResourceChooser.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, title: str | None = None, label: str | None = None, pattern: Gimp.Pattern | None = None) -> PatternChooser: ...
class PatternChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        PatternChooserClass()
    """
    @property
    def parent_class(self) -> ResourceChooserClass: ...
class PickButton(Gtk.Button):
    """
    :Constructors:

    ::

        PickButton(**properties)
        new() -> Gtk.Widget

    Object GimpPickButton

    Signals from GimpPickButton:
      color-picked (GeglColor)

    Signals from GtkButton:
      activate ()
      pressed ()
      released ()
      clicked ()
      enter ()
      leave ()

    Properties from GtkButton:
      label -> gchararray: Label
        Text of the label widget inside the button, if the button contains a label widget
      image -> GtkWidget: Image widget
        Child widget to appear next to the button text
      relief -> GtkReliefStyle: Border relief
        The border relief style
      use-underline -> gboolean: Use underline
        If set, an underline in the text indicates the next character should be used for the mnemonic accelerator key
      use-stock -> gboolean: Use stock
        If set, the label is used to pick a stock item instead of being displayed
      xalign -> gfloat: Horizontal alignment for child
        Horizontal position of child in available space. 0.0 is left aligned, 1.0 is right aligned
      yalign -> gfloat: Vertical alignment for child
        Vertical position of child in available space. 0.0 is top aligned, 1.0 is bottom aligned
      image-position -> GtkPositionType: Image position
        The position of the image relative to the text
      always-show-image -> gboolean: Always show image
        Whether the image will always be shown

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Button.Props):
        action_name: str | None
        @property
        def action_target(self) -> GLib.Variant | None: ...
        @action_target.setter
        def action_target(self, value: GLib.Variant) -> None: ...
        related_action: Gtk.Action
        use_action_appearance: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Button: ...
    def __init__(self, *, action_name: str | None = ..., action_target: GLib.Variant = ..., related_action: Gtk.Action = ..., use_action_appearance: bool = ..., always_show_image: bool = ..., image: Gtk.Widget | None = ..., image_position: Gtk._PositionTypeValueType = ..., label: str = ..., relief: Gtk._ReliefStyleValueType = ..., use_stock: bool = ..., use_underline: bool = ..., xalign: float = ..., yalign: float = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_color_picked(self, color: Gegl.Color, /) -> None: ...
    @classmethod
    def new(cls) -> PickButton: ...
class PickButtonClass(_gi.Struct):
    """
    :Constructors:

    ::

        PickButtonClass()
    """
    @property
    def parent_class(self) -> Gtk.ButtonClass: ...
    @property
    def color_picked(self) -> Callable[[PickButton, Gegl.Color], None]: ...
class Preview(Gtk.Box):
    """
    :Constructors:

    ::

        Preview(**properties)

    Object GimpPreview

    Signals from GimpPreview:
      invalidated ()

    Properties from GimpPreview:
      update -> gboolean: Update
        Whether the preview should update automatically

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        update: bool
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Box: ...
    def __init__(self, *, update: bool = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_draw(self) -> None: ...
    def do_draw_buffer(self, buffer: Sequence[int], rowstride: int, /) -> None: ...
    def do_draw_thumb(self, area: PreviewArea, width: int, height: int, /) -> None: ...
    def do_invalidated(self) -> None: ...
    def do_set_cursor(self) -> None: ...
    def do_transform(self, src_x: int, src_y: int, /) -> tuple[int, int]: ...
    def do_untransform(self, src_x: int, src_y: int, /) -> tuple[int, int]: ...
    def draw(self) -> None: ...
    def draw_buffer(self, buffer: Sequence[int], rowstride: int) -> None: ...
    def get_area(self) -> PreviewArea: ...
    def get_bounds(self) -> tuple[int, int, int, int]: ...
    def get_controls(self) -> Gtk.Box: ...
    def get_default_cursor(self) -> Gdk.Cursor: ...
    def get_frame(self) -> Gtk.AspectFrame: ...
    def get_grid(self) -> Gtk.Grid: ...
    def get_offsets(self) -> tuple[int, int]: ...
    def get_position(self) -> tuple[int, int]: ...
    def get_size(self) -> tuple[int, int]: ...
    def get_update(self) -> bool: ...
    def invalidate(self) -> None: ...
    def set_bounds(self, xmin: int, ymin: int, xmax: int, ymax: int) -> None: ...
    def set_default_cursor(self, cursor: Gdk.Cursor) -> None: ...
    def set_offsets(self, xoff: int, yoff: int) -> None: ...
    def set_size(self, width: int, height: int) -> None: ...
    def set_update(self, update: bool) -> None: ...
    def transform(self, src_x: int, src_y: int) -> tuple[int, int]: ...
    def untransform(self, src_x: int, src_y: int) -> tuple[int, int]: ...
class PreviewArea(Gtk.DrawingArea):
    """
    :Constructors:

    ::

        PreviewArea(**properties)
        new() -> Gtk.Widget

    Object GimpPreviewArea

    Properties from GimpPreviewArea:
      check-size -> GimpCheckSize: Check Size
        The size of the checkerboard pattern indicating transparency
      check-type -> GimpCheckType: Check Style
        The colors of the checkerboard pattern indicating transparency
      check-custom-color1 -> GeglColor: Custom Checks Color 1
        The first color of the checkerboard pattern indicating transparency
      check-custom-color2 -> GeglColor: Custom Checks Color 2
        The second color of the checkerboard pattern indicating transparency

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.DrawingArea.Props):
        check_custom_color1: Gegl.Color | None
        check_custom_color2: Gegl.Color | None
        @property
        def check_size(self) -> Gimp.CheckSize: ...
        @check_size.setter
        def check_size(self, value: Gimp._CheckSizeValueType) -> None: ...
        @property
        def check_type(self) -> Gimp.CheckType: ...
        @check_type.setter
        def check_type(self, value: Gimp._CheckTypeValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, check_custom_color1: Gegl.Color | None = ..., check_custom_color2: Gegl.Color | None = ..., check_size: Gimp._CheckSizeValueType = ..., check_type: Gimp._CheckTypeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def blend(self, x: int, y: int, width: int, height: int, type: Gimp._ImageTypeValueType, buf1: Sequence[int], rowstride1: int, buf2: Sequence[int], rowstride2: int, opacity: int) -> None: ...
    def draw(self, x: int, y: int, width: int, height: int, type: Gimp._ImageTypeValueType, buf: Sequence[int], rowstride: int) -> None: ...
    def fill(self, x: int, y: int, width: int, height: int, red: int, green: int, blue: int) -> None: ...
    def get_size(self) -> tuple[int, int]: ...
    def mask(self, x: int, y: int, width: int, height: int, type: Gimp._ImageTypeValueType, buf1: Sequence[int], rowstride1: int, buf2: Sequence[int], rowstride2: int, mask: Sequence[int], rowstride_mask: int) -> None: ...
    def menu_popup(self, event: Gdk.EventButton | None = None) -> None: ...
    @classmethod
    def new(cls) -> PreviewArea: ...
    def reset(self) -> None: ...
    def set_color_config(self, config: Gimp.ColorConfig) -> None: ...
    def set_colormap(self, colormap: Sequence[int], num_colors: int) -> None: ...
    def set_max_size(self, width: int, height: int) -> None: ...
    def set_offsets(self, x: int, y: int) -> None: ...
class PreviewAreaClass(_gi.Struct):
    """
    :Constructors:

    ::

        PreviewAreaClass()
    """
    @property
    def parent_class(self) -> Gtk.DrawingAreaClass: ...
class PreviewClass(_gi.Struct):
    """
    :Constructors:

    ::

        PreviewClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
    @property
    def draw(self) -> Callable[[Preview], None]: ...
    @property
    def draw_thumb(self) -> Callable[[Preview, PreviewArea, int, int], None]: ...
    @property
    def draw_buffer(self) -> Callable[[Preview, Sequence[int], int], None]: ...
    @property
    def set_cursor(self) -> Callable[[Preview], None]: ...
    @property
    def transform(self) -> Callable[[Preview, int, int], tuple[int, int]]: ...
    @property
    def untransform(self) -> Callable[[Preview, int, int], tuple[int, int]]: ...
    @property
    def invalidated(self) -> Callable[[Preview], None]: ...
class ProcBrowserDialog(Dialog):
    """
    :Constructors:

    ::

        ProcBrowserDialog(**properties)

    Object GimpProcBrowserDialog

    Signals from GimpProcBrowserDialog:
      selection-changed ()
      row-activated ()

    Properties from GimpDialog:
      help-func -> gpointer: Help Func
        The help function to call when F1 is hit
      help-id -> gchararray: Help ID
        The help ID to pass to help-func
      parent -> GtkWidget: Parent
        The dialog's parent widget

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    def __init__(self, *, help_func: int | Any | None = ..., help_id: str | None = ..., parent: Gtk.Widget | None = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_selected(self) -> str | None: ...
class ProcBrowserDialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        ProcBrowserDialogClass()
    """
    @property
    def parent_class(self) -> DialogClass: ...
class ProcedureDialog(Dialog):
    """
    :Constructors:

    ::

        ProcedureDialog(**properties)
        new(procedure:Gimp.Procedure, config:Gimp.ProcedureConfig, title:str=None) -> Gtk.Widget

    Object GimpProcedureDialog

    Properties from GimpProcedureDialog:
      procedure -> GimpProcedure: Procedure
        The GimpProcedure this dialog is used with
      config -> GimpProcedureConfig: Config
        The GimpProcedureConfig this dialog is editing

    Properties from GimpDialog:
      help-func -> gpointer: Help Func
        The help function to call when F1 is hit
      help-id -> gchararray: Help ID
        The help ID to pass to help-func
      parent -> GtkWidget: Parent
        The dialog's parent widget

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Dialog.Props):
        config: Gimp.ProcedureConfig | None
        @property
        def procedure(self) -> Gimp.Procedure | None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Dialog: ...
    def __init__(self, *, config: Gimp.ProcedureConfig | None = ..., procedure: Gimp.Procedure | None = ..., help_func: int | Any | None = ..., help_id: str | None = ..., parent: Gtk.Widget | None = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_fill_end(self, procedure: Gimp.Procedure, config: Gimp.ProcedureConfig, /) -> None: ...
    def do_fill_start(self, procedure: Gimp.Procedure, config: Gimp.ProcedureConfig, /) -> None: ...
    def fill(self, properties: list[str] | None = None) -> None: ...
    def fill_box(self, container_id: str, properties: list[str] | None = None) -> Gtk.Widget: ...
    def fill_expander(self, container_id: str, title_id: str | None, invert_title: bool, contents_id: str | None = None) -> Gtk.Widget: ...
    def fill_flowbox(self, container_id: str, properties: list[str] | None = None) -> Gtk.Widget: ...
    def fill_frame(self, container_id: str, title_id: str | None, invert_title: bool, contents_id: str | None = None) -> Gtk.Widget: ...
    def fill_notebook(self, container_id: str, label_list: list[str], page_list: list[str]) -> Gtk.Widget: ...
    def fill_paned(self, container_id: str, orientation: Gtk._OrientationValueType, child1_id: str | None = None, child2_id: str | None = None) -> Gtk.Widget: ...
    def fill_scrolled_window(self, container_id: str, contents_id: str) -> Gtk.Widget: ...
    def get_color_widget(self, property: str, editable: bool, type: _ColorAreaTypeValueType) -> Gtk.Widget: ...
    def get_coordinates(self, coordinates_id: str, x_property: str, y_property: str, unit_property: str, unit_format: str, update_policy: _SizeEntryUpdatePolicyValueType, x_resolution: float, y_resolution: float) -> Gtk.Widget: ...
    def get_drawable_preview(self, preview_id: str, drawable: Gimp.Drawable) -> Gtk.Widget: ...
    def get_int_combo(self, property: str, store: IntStore) -> Gtk.Widget: ...
    def get_int_radio(self, property: str, store: IntStore) -> Gtk.Widget: ...
    def get_label(self, label_id: str, text: str, is_markup: bool, with_mnemonic: bool) -> Gtk.Widget: ...
    def get_scale_entry(self, property: str, factor: float) -> Gtk.Widget: ...
    def get_size_entry(self, property: str, property_is_pixel: bool, unit_property: str, unit_format: str, update_policy: _SizeEntryUpdatePolicyValueType, resolution: float) -> Gtk.Widget: ...
    def get_spin_scale(self, property: str, factor: float) -> Gtk.Widget: ...
    def get_widget(self, property: str, widget_type: type[Any]) -> Gtk.Widget: ...
    @classmethod
    def new(cls, procedure: Gimp.Procedure, config: Gimp.ProcedureConfig, title: str | None = None) -> ProcedureDialog: ...
    def run(self) -> bool: ...
    def set_ok_label(self, ok_label: str) -> None: ...
    def set_sensitive(self, property: str, sensitive: bool, config: GObject.Object | None, config_property: str | None, config_invert: bool) -> None: ...
    def set_sensitive_if_in(self, property: str, config: GObject.Object | None, config_property: str, values: Gimp.ValueArray, in_values: bool) -> None: ...
class ProcedureDialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        ProcedureDialogClass()
    """
    @property
    def parent_class(self) -> DialogClass: ...
    @property
    def fill_start(self) -> Callable[[ProcedureDialog, Gimp.Procedure, Gimp.ProcedureConfig], None]: ...
    @property
    def fill_end(self) -> Callable[[ProcedureDialog, Gimp.Procedure, Gimp.ProcedureConfig], None]: ...
    @property
    def fill_list(self) -> int: ...
class ProgressBar(Gtk.ProgressBar):
    """
    :Constructors:

    ::

        ProgressBar(**properties)
        new() -> Gtk.Widget

    Object GimpProgressBar

    Properties from GtkProgressBar:
      fraction -> gdouble: Fraction
        The fraction of total work that has been completed
      pulse-step -> gdouble: Pulse Step
        The fraction of total progress to move the bouncing block when pulsed
      inverted -> gboolean: Inverted
        Invert the direction in which the progress bar grows
      text -> gchararray: Text
        Text to be displayed in the progress bar
      show-text -> gboolean: Show text
        Whether the progress is shown as text.
      ellipsize -> PangoEllipsizeMode: Ellipsize
        The preferred place to ellipsize the string, if the progress bar does not have enough room to display the entire string, if at all.

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ProgressBar.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., ellipsize: Pango._EllipsizeModeValueType = ..., fraction: float = ..., inverted: bool = ..., pulse_step: float = ..., show_text: bool = ..., text: str | None = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls) -> ProgressBar: ...
class ProgressBarClass(_gi.Struct):
    """
    :Constructors:

    ::

        ProgressBarClass()
    """
    @property
    def parent_class(self) -> Gtk.ProgressBarClass: ...
class ResourceChooser(Gtk.Box):
    """
    :Constructors:

    ::

        ResourceChooser(**properties)

    Object GimpResourceChooser

    Signals from GimpResourceChooser:
      resource-set (GObject, gboolean)

    Properties from GimpResourceChooser:
      title -> gchararray: Title
        The title to be used for the resource selection popup dialog
      label -> gchararray: Label
        The label to be used next to the button
      resource -> GimpResource: Resource
        The currently selected resource

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Box.Props):
        @property
        def label(self) -> str: ...
        resource: Gimp.Resource
        @property
        def title(self) -> str | None: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.Box: ...
    def __init__(self, *, label: str | None = ..., resource: Gimp.Resource = ..., title: str | None = ..., orientation: Gtk._OrientationValueType = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def do_draw_interior(self) -> None: ...
    def do_resource_set(self, resource: Gimp.Resource, dialog_closing: bool, /) -> None: ...
    def get_label(self) -> Gtk.Widget: ...
    def get_resource(self) -> Gimp.Resource: ...
    def set_resource(self, resource: Gimp.Resource) -> None: ...
class ResourceChooserClass(_gi.Struct):
    """
    :Constructors:

    ::

        ResourceChooserClass()
    """
    @property
    def parent_class(self) -> Gtk.BoxClass: ...
    @property
    def resource_set(self) -> Callable[[ResourceChooser, Gimp.Resource, bool], None]: ...
    @property
    def draw_interior(self) -> Callable[[ResourceChooser], None]: ...
    @property
    def resource_type(self) -> type[Any]: ...
    @property
    def padding(self) -> list[int]: ...
class Ruler(Gtk.Widget):
    """
    :Constructors:

    ::

        Ruler(**properties)
        new(orientation:Gtk.Orientation) -> Gtk.Widget

    Object GimpRuler

    Properties from GimpRuler:
      orientation -> GtkOrientation: Orientation
        The orientation of the ruler
      unit -> GimpUnit: Unit
        Unit of ruler
      lower -> gdouble: Lower
        Lower limit of ruler
      upper -> gdouble: Upper
        Upper limit of ruler
      position -> gdouble: Position
        Position of mark on the ruler
      max-size -> gdouble: Max Size
        Maximum size of the ruler

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Widget.Props):
        lower: float
        max_size: float
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
        position: float
        unit: Gimp.Unit
        upper: float
    @property
    def props(self) -> Props: ...
    def __init__(self, *, lower: float = ..., max_size: float = ..., orientation: Gtk._OrientationValueType = ..., position: float = ..., unit: Gimp.Unit = ..., upper: float = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def add_track_widget(self, widget: Gtk.Widget) -> None: ...
    def get_position(self) -> float: ...
    def get_range(self) -> tuple[float, float, float]: ...
    def get_unit(self) -> Gimp.Unit: ...
    @classmethod
    def new(cls, orientation: Gtk._OrientationValueType) -> Ruler: ...
    def remove_track_widget(self, widget: Gtk.Widget) -> None: ...
    def set_position(self, position: float) -> None: ...
    def set_range(self, lower: float, upper: float, max_size: float) -> None: ...
    def set_unit(self, unit: Gimp.Unit) -> None: ...
class RulerClass(_gi.Struct):
    """
    :Constructors:

    ::

        RulerClass()
    """
    @property
    def parent_class(self) -> Gtk.WidgetClass: ...
class ScaleEntry(LabelSpin):
    """
    :Constructors:

    ::

        ScaleEntry(**properties)
        new(text:str, value:float, lower:float, upper:float, digits:int) -> Gtk.Widget

    Object GimpScaleEntry

    Signals from GimpLabelSpin:
      value-changed ()

    Properties from GimpLabelSpin:
      value -> gdouble: value
        Current value
      lower -> gdouble: lower
        Minimum value
      upper -> gdouble: upper
        Max value
      digits -> gint: digits
        The number of decimal places to display

    Signals from GimpLabeled:
      mnemonic-widget-changed (GtkWidget)

    Properties from GimpLabeled:
      label -> gchararray: Label text
        The text of the label part of this widget

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(LabelSpin.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> LabelSpin: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., digits: int = ..., lower: float = ..., upper: float = ..., value: float = ..., label: str | None = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_logarithmic(self) -> bool: ...
    def get_range(self) -> Gtk.Range: ...
    @classmethod
    def new(cls, text: str, value: float, lower: float, upper: float, digits: int) -> ScaleEntry: ...
    def set_bounds(self, lower: float, upper: float, limit_scale: bool) -> None: ...
    def set_logarithmic(self, logarithmic: bool) -> None: ...
class ScaleEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        ScaleEntryClass()
    """
    @property
    def parent_class(self) -> LabelSpinClass: ...
    @property
    def new_range_widget(self) -> int: ...
class ScrolledPreview(Preview):
    """
    :Constructors:

    ::

        ScrolledPreview(**properties)

    Object GimpScrolledPreview

    Signals from GimpPreview:
      invalidated ()

    Properties from GimpPreview:
      update -> gboolean: Update
        Whether the preview should update automatically

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Preview.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Preview: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., update: bool = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def freeze(self) -> None: ...
    def get_adjustments(self) -> tuple[Gtk.Adjustment, Gtk.Adjustment]: ...
    def set_policy(self, hscrollbar_policy: Gtk._PolicyTypeValueType, vscrollbar_policy: Gtk._PolicyTypeValueType) -> None: ...
    def set_position(self, x: int, y: int) -> None: ...
    def thaw(self) -> None: ...
class ScrolledPreviewClass(_gi.Struct):
    """
    :Constructors:

    ::

        ScrolledPreviewClass()
    """
    @property
    def parent_class(self) -> PreviewClass: ...
class SizeEntry(Gtk.Grid):
    """
    :Constructors:

    ::

        SizeEntry(**properties)
        new(number_of_fields:int, unit:Gimp.Unit, unit_format:str, menu_show_pixels:bool, menu_show_percent:bool, show_refval:bool, spinbutton_width:int, update_policy:GimpUi.SizeEntryUpdatePolicy) -> Gtk.Widget

    Object GimpSizeEntry

    Signals from GimpSizeEntry:
      value-changed ()
      refval-changed ()
      unit-changed ()

    Properties from GtkGrid:
      row-spacing -> gint: Row spacing
        The amount of space between two consecutive rows
      column-spacing -> gint: Column spacing
        The amount of space between two consecutive columns
      row-homogeneous -> gboolean: Row Homogeneous
        If TRUE, the rows are all the same height
      column-homogeneous -> gboolean: Column Homogeneous
        If TRUE, the columns are all the same width
      baseline-row -> gint: Baseline Row
        The row to align the to the baseline when valign is GTK_ALIGN_BASELINE

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.Grid.Props):
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, orientation: Gtk._OrientationValueType = ..., baseline_row: int = ..., column_homogeneous: bool = ..., column_spacing: int = ..., row_homogeneous: bool = ..., row_spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def add_field(self, value_spinbutton: Gtk.SpinButton, refval_spinbutton: Gtk.SpinButton | None = None) -> None: ...
    def attach_label(self, text: str, row: int, column: int, alignment: float) -> Gtk.Widget: ...
    def get_help_widget(self, field: int) -> Gtk.Widget: ...
    def get_n_fields(self) -> int: ...
    def get_refval(self, field: int) -> float: ...
    def get_unit(self) -> Gimp.Unit: ...
    def get_unit_combo(self) -> UnitComboBox: ...
    def get_update_policy(self) -> SizeEntryUpdatePolicy: ...
    def get_value(self, field: int) -> float: ...
    def grab_focus(self) -> None: ...
    @classmethod
    def new(cls, number_of_fields: int, unit: Gimp.Unit, unit_format: str, menu_show_pixels: bool, menu_show_percent: bool, show_refval: bool, spinbutton_width: int, update_policy: _SizeEntryUpdatePolicyValueType) -> SizeEntry: ...
    def set_activates_default(self, setting: bool) -> None: ...
    def set_pixel_digits(self, digits: int) -> None: ...
    def set_refval(self, field: int, refval: float) -> None: ...
    def set_refval_boundaries(self, field: int, lower: float, upper: float) -> None: ...
    def set_refval_digits(self, field: int, digits: int) -> None: ...
    def set_resolution(self, field: int, resolution: float, keep_size: bool) -> None: ...
    def set_size(self, field: int, lower: float, upper: float) -> None: ...
    def set_unit(self, unit: Gimp.Unit) -> None: ...
    def set_value(self, field: int, value: float) -> None: ...
    def set_value_boundaries(self, field: int, lower: float, upper: float) -> None: ...
    def show_unit_menu(self, show: bool) -> None: ...
class SizeEntryClass(_gi.Struct):
    """
    :Constructors:

    ::

        SizeEntryClass()
    """
    @property
    def parent_class(self) -> Gtk.GridClass: ...
class SpinButton(Gtk.SpinButton):
    """
    :Constructors:

    ::

        SpinButton(**properties)
        new(adjustment:Gtk.Adjustment=None, climb_rate:float, digits:int) -> Gtk.Widget
        new_with_range(min:float, max:float, step:float) -> Gtk.Widget

    Object GimpSpinButton

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkSpinButton:
      value-changed ()
      change-value (GtkScrollType)
      input (gpointer) -> gint
      output () -> gboolean
      wrapped ()

    Properties from GtkSpinButton:
      adjustment -> GtkAdjustment: Adjustment
        The adjustment that holds the value of the spin button
      climb-rate -> gdouble: Climb Rate
        The acceleration rate when you hold down a button or key
      digits -> guint: Digits
        The number of decimal places to display
      snap-to-ticks -> gboolean: Snap to Ticks
        Whether erroneous values are automatically changed to a spin button's nearest step increment
      numeric -> gboolean: Numeric
        Whether non-numeric characters should be ignored
      wrap -> gboolean: Wrap
        Whether a spin button should wrap upon reaching its limits
      update-policy -> GtkSpinButtonUpdatePolicy: Update Policy
        Whether the spin button should update always, or only when the value is legal
      value -> gdouble: Value
        Reads the current value, or sets a new value

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkEntry:
      activate ()
      populate-popup (GtkWidget)
      move-cursor (GtkMovementStep, gint, gboolean)
      insert-at-cursor (gchararray)
      delete-from-cursor (GtkDeleteType, gint)
      backspace ()
      cut-clipboard ()
      copy-clipboard ()
      paste-clipboard ()
      toggle-overwrite ()
      toggle-direction ()
      icon-press (GtkEntryIconPosition, GdkEvent)
      icon-release (GtkEntryIconPosition, GdkEvent)
      preedit-changed (gchararray)
      insert-emoji ()

    Properties from GtkEntry:
      buffer -> GtkEntryBuffer: Text Buffer
        Text buffer object which actually stores entry text
      cursor-position -> gint: Cursor Position
        The current position of the insertion cursor in chars
      selection-bound -> gint: Selection Bound
        The position of the opposite end of the selection from the cursor in chars
      editable -> gboolean: Editable
        Whether the entry contents can be edited
      max-length -> gint: Maximum length
        Maximum number of characters for this entry. Zero if no maximum
      visibility -> gboolean: Visibility
        FALSE displays the "invisible char" instead of the actual text (password mode)
      has-frame -> gboolean: Has Frame
        FALSE removes outside bevel from entry
      inner-border -> GtkBorder: Inner Border
        Border between text and frame. Overrides the inner-border style property
      invisible-char -> guint: Invisible character
        The character to use when masking entry contents (in "password mode")
      activates-default -> gboolean: Activates default
        Whether to activate the default widget (such as the default button in a dialog) when Enter is pressed
      width-chars -> gint: Width in chars
        Number of characters to leave space for in the entry
      max-width-chars -> gint: Maximum width in characters
        The desired maximum width of the entry, in characters
      scroll-offset -> gint: Scroll offset
        Number of pixels of the entry scrolled off the screen to the left
      text -> gchararray: Text
        The contents of the entry
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      truncate-multiline -> gboolean: Truncate multiline
        Whether to truncate multiline pastes to one line.
      shadow-type -> GtkShadowType: Shadow type
        Which kind of shadow to draw around the entry when has-frame is set
      overwrite-mode -> gboolean: Overwrite mode
        Whether new text overwrites existing text
      text-length -> guint: Text length
        Length of the text currently in the entry
      invisible-char-set -> gboolean: Invisible character set
        Whether the invisible character has been set
      caps-lock-warning -> gboolean: Caps Lock warning
        Whether password entries will show a warning when Caps Lock is on
      progress-fraction -> gdouble: Progress Fraction
        The current fraction of the task that's been completed
      progress-pulse-step -> gdouble: Progress Pulse Step
        The fraction of total entry width to move the progress bouncing block for each call to gtk_entry_progress_pulse()
      primary-icon-pixbuf -> GdkPixbuf: Primary pixbuf
        Primary pixbuf for the entry
      secondary-icon-pixbuf -> GdkPixbuf: Secondary pixbuf
        Secondary pixbuf for the entry
      primary-icon-stock -> gchararray: Primary stock ID
        Stock ID for primary icon
      secondary-icon-stock -> gchararray: Secondary stock ID
        Stock ID for secondary icon
      primary-icon-name -> gchararray: Primary icon name
        Icon name for primary icon
      secondary-icon-name -> gchararray: Secondary icon name
        Icon name for secondary icon
      primary-icon-gicon -> GIcon: Primary GIcon
        GIcon for primary icon
      secondary-icon-gicon -> GIcon: Secondary GIcon
        GIcon for secondary icon
      primary-icon-storage-type -> GtkImageType: Primary storage type
        The representation being used for primary icon
      secondary-icon-storage-type -> GtkImageType: Secondary storage type
        The representation being used for secondary icon
      primary-icon-activatable -> gboolean: Primary icon activatable
        Whether the primary icon is activatable
      secondary-icon-activatable -> gboolean: Secondary icon activatable
        Whether the secondary icon is activatable
      primary-icon-sensitive -> gboolean: Primary icon sensitive
        Whether the primary icon is sensitive
      secondary-icon-sensitive -> gboolean: Secondary icon sensitive
        Whether the secondary icon is sensitive
      primary-icon-tooltip-text -> gchararray: Primary icon tooltip text
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-text -> gchararray: Secondary icon tooltip text
        The contents of the tooltip on the secondary icon
      primary-icon-tooltip-markup -> gchararray: Primary icon tooltip markup
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-markup -> gchararray: Secondary icon tooltip markup
        The contents of the tooltip on the secondary icon
      im-module -> gchararray: IM module
        Which IM module should be used
      placeholder-text -> gchararray: Placeholder text
        Show text in the entry when it's empty and unfocused
      completion -> GtkEntryCompletion: Completion
        The auxiliary completion object
      input-purpose -> GtkInputPurpose: Purpose
        Purpose of the text field
      input-hints -> GtkInputHints: hints
        Hints for the text field behaviour
      attributes -> PangoAttrList: Attributes
        A list of style attributes to apply to the text of the label
      populate-all -> gboolean: Populate all
        Whether to emit ::populate-popup for touch popups
      tabs -> PangoTabArray: Tabs
        A list of tabstop locations to apply to the text of the entry
      show-emoji-icon -> gboolean: Emoji icon
        Whether to show an icon for Emoji
      enable-emoji-completion -> gboolean: Enable Emoji completion
        Whether to suggest Emoji replacements

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.SpinButton.Props):
        editing_canceled: bool
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.SpinButton: ...
    def __init__(self, *, editing_canceled: bool = ..., orientation: Gtk._OrientationValueType = ..., adjustment: Gtk.Adjustment = ..., climb_rate: float = ..., digits: int = ..., numeric: bool = ..., snap_to_ticks: bool = ..., update_policy: Gtk._SpinButtonUpdatePolicyValueType = ..., value: float = ..., wrap: bool = ..., activates_default: bool = ..., attributes: Pango.AttrList = ..., buffer: Gtk.EntryBuffer = ..., caps_lock_warning: bool = ..., completion: Gtk.EntryCompletion | None = ..., editable: bool = ..., enable_emoji_completion: bool = ..., has_frame: bool = ..., im_module: str | None = ..., inner_border: Gtk.Border | None = ..., input_hints: Gtk._InputHintsValueType = ..., input_purpose: Gtk._InputPurposeValueType = ..., invisible_char: int = ..., invisible_char_set: bool = ..., max_length: int = ..., max_width_chars: int = ..., overwrite_mode: bool = ..., placeholder_text: str | None = ..., populate_all: bool = ..., primary_icon_activatable: bool = ..., primary_icon_gicon: Gio.Icon | None = ..., primary_icon_name: str | None = ..., primary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., primary_icon_sensitive: bool = ..., primary_icon_stock: str | None = ..., primary_icon_tooltip_markup: str | None = ..., primary_icon_tooltip_text: str | None = ..., progress_fraction: float = ..., progress_pulse_step: float = ..., secondary_icon_activatable: bool = ..., secondary_icon_gicon: Gio.Icon | None = ..., secondary_icon_name: str | None = ..., secondary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., secondary_icon_sensitive: bool = ..., secondary_icon_stock: str | None = ..., secondary_icon_tooltip_markup: str | None = ..., secondary_icon_tooltip_text: str | None = ..., shadow_type: Gtk._ShadowTypeValueType = ..., show_emoji_icon: bool = ..., tabs: Pango.TabArray = ..., text: str = ..., truncate_multiline: bool = ..., visibility: bool = ..., width_chars: int = ..., xalign: float = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, adjustment: Gtk.Adjustment | None, climb_rate: float, digits: int) -> SpinButton: ...
    @classmethod
    def new_with_range(cls, min: float, max: float, step: float) -> SpinButton: ...
class SpinButtonClass(_gi.Struct):
    """
    :Constructors:

    ::

        SpinButtonClass()
    """
    @property
    def parent_class(self) -> Gtk.SpinButtonClass: ...
class SpinScale(SpinButton):
    """
    :Constructors:

    ::

        SpinScale(**properties)
        new(adjustment:Gtk.Adjustment, label:str, digits:int) -> Gtk.Widget

    Object GimpSpinScale

    Properties from GimpSpinScale:
      label -> gchararray: label

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkSpinButton:
      value-changed ()
      change-value (GtkScrollType)
      input (gpointer) -> gint
      output () -> gboolean
      wrapped ()

    Properties from GtkSpinButton:
      adjustment -> GtkAdjustment: Adjustment
        The adjustment that holds the value of the spin button
      climb-rate -> gdouble: Climb Rate
        The acceleration rate when you hold down a button or key
      digits -> guint: Digits
        The number of decimal places to display
      snap-to-ticks -> gboolean: Snap to Ticks
        Whether erroneous values are automatically changed to a spin button's nearest step increment
      numeric -> gboolean: Numeric
        Whether non-numeric characters should be ignored
      wrap -> gboolean: Wrap
        Whether a spin button should wrap upon reaching its limits
      update-policy -> GtkSpinButtonUpdatePolicy: Update Policy
        Whether the spin button should update always, or only when the value is legal
      value -> gdouble: Value
        Reads the current value, or sets a new value

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkEntry:
      activate ()
      populate-popup (GtkWidget)
      move-cursor (GtkMovementStep, gint, gboolean)
      insert-at-cursor (gchararray)
      delete-from-cursor (GtkDeleteType, gint)
      backspace ()
      cut-clipboard ()
      copy-clipboard ()
      paste-clipboard ()
      toggle-overwrite ()
      toggle-direction ()
      icon-press (GtkEntryIconPosition, GdkEvent)
      icon-release (GtkEntryIconPosition, GdkEvent)
      preedit-changed (gchararray)
      insert-emoji ()

    Properties from GtkEntry:
      buffer -> GtkEntryBuffer: Text Buffer
        Text buffer object which actually stores entry text
      cursor-position -> gint: Cursor Position
        The current position of the insertion cursor in chars
      selection-bound -> gint: Selection Bound
        The position of the opposite end of the selection from the cursor in chars
      editable -> gboolean: Editable
        Whether the entry contents can be edited
      max-length -> gint: Maximum length
        Maximum number of characters for this entry. Zero if no maximum
      visibility -> gboolean: Visibility
        FALSE displays the "invisible char" instead of the actual text (password mode)
      has-frame -> gboolean: Has Frame
        FALSE removes outside bevel from entry
      inner-border -> GtkBorder: Inner Border
        Border between text and frame. Overrides the inner-border style property
      invisible-char -> guint: Invisible character
        The character to use when masking entry contents (in "password mode")
      activates-default -> gboolean: Activates default
        Whether to activate the default widget (such as the default button in a dialog) when Enter is pressed
      width-chars -> gint: Width in chars
        Number of characters to leave space for in the entry
      max-width-chars -> gint: Maximum width in characters
        The desired maximum width of the entry, in characters
      scroll-offset -> gint: Scroll offset
        Number of pixels of the entry scrolled off the screen to the left
      text -> gchararray: Text
        The contents of the entry
      xalign -> gfloat: X align
        The horizontal alignment, from 0 (left) to 1 (right). Reversed for RTL layouts.
      truncate-multiline -> gboolean: Truncate multiline
        Whether to truncate multiline pastes to one line.
      shadow-type -> GtkShadowType: Shadow type
        Which kind of shadow to draw around the entry when has-frame is set
      overwrite-mode -> gboolean: Overwrite mode
        Whether new text overwrites existing text
      text-length -> guint: Text length
        Length of the text currently in the entry
      invisible-char-set -> gboolean: Invisible character set
        Whether the invisible character has been set
      caps-lock-warning -> gboolean: Caps Lock warning
        Whether password entries will show a warning when Caps Lock is on
      progress-fraction -> gdouble: Progress Fraction
        The current fraction of the task that's been completed
      progress-pulse-step -> gdouble: Progress Pulse Step
        The fraction of total entry width to move the progress bouncing block for each call to gtk_entry_progress_pulse()
      primary-icon-pixbuf -> GdkPixbuf: Primary pixbuf
        Primary pixbuf for the entry
      secondary-icon-pixbuf -> GdkPixbuf: Secondary pixbuf
        Secondary pixbuf for the entry
      primary-icon-stock -> gchararray: Primary stock ID
        Stock ID for primary icon
      secondary-icon-stock -> gchararray: Secondary stock ID
        Stock ID for secondary icon
      primary-icon-name -> gchararray: Primary icon name
        Icon name for primary icon
      secondary-icon-name -> gchararray: Secondary icon name
        Icon name for secondary icon
      primary-icon-gicon -> GIcon: Primary GIcon
        GIcon for primary icon
      secondary-icon-gicon -> GIcon: Secondary GIcon
        GIcon for secondary icon
      primary-icon-storage-type -> GtkImageType: Primary storage type
        The representation being used for primary icon
      secondary-icon-storage-type -> GtkImageType: Secondary storage type
        The representation being used for secondary icon
      primary-icon-activatable -> gboolean: Primary icon activatable
        Whether the primary icon is activatable
      secondary-icon-activatable -> gboolean: Secondary icon activatable
        Whether the secondary icon is activatable
      primary-icon-sensitive -> gboolean: Primary icon sensitive
        Whether the primary icon is sensitive
      secondary-icon-sensitive -> gboolean: Secondary icon sensitive
        Whether the secondary icon is sensitive
      primary-icon-tooltip-text -> gchararray: Primary icon tooltip text
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-text -> gchararray: Secondary icon tooltip text
        The contents of the tooltip on the secondary icon
      primary-icon-tooltip-markup -> gchararray: Primary icon tooltip markup
        The contents of the tooltip on the primary icon
      secondary-icon-tooltip-markup -> gchararray: Secondary icon tooltip markup
        The contents of the tooltip on the secondary icon
      im-module -> gchararray: IM module
        Which IM module should be used
      placeholder-text -> gchararray: Placeholder text
        Show text in the entry when it's empty and unfocused
      completion -> GtkEntryCompletion: Completion
        The auxiliary completion object
      input-purpose -> GtkInputPurpose: Purpose
        Purpose of the text field
      input-hints -> GtkInputHints: hints
        Hints for the text field behaviour
      attributes -> PangoAttrList: Attributes
        A list of style attributes to apply to the text of the label
      populate-all -> gboolean: Populate all
        Whether to emit ::populate-popup for touch popups
      tabs -> PangoTabArray: Tabs
        A list of tabstop locations to apply to the text of the entry
      show-emoji-icon -> gboolean: Emoji icon
        Whether to show an icon for Emoji
      enable-emoji-completion -> gboolean: Enable Emoji completion
        Whether to suggest Emoji replacements

    Signals from GtkEditable:
      changed ()
      insert-text (gchararray, gint, gpointer)
      delete-text (gint, gint)

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(SpinButton.Props):
        label: str
        editing_canceled: bool
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, label: str = ..., editing_canceled: bool = ..., orientation: Gtk._OrientationValueType = ..., adjustment: Gtk.Adjustment = ..., climb_rate: float = ..., digits: int = ..., numeric: bool = ..., snap_to_ticks: bool = ..., update_policy: Gtk._SpinButtonUpdatePolicyValueType = ..., value: float = ..., wrap: bool = ..., activates_default: bool = ..., attributes: Pango.AttrList = ..., buffer: Gtk.EntryBuffer = ..., caps_lock_warning: bool = ..., completion: Gtk.EntryCompletion | None = ..., editable: bool = ..., enable_emoji_completion: bool = ..., has_frame: bool = ..., im_module: str | None = ..., inner_border: Gtk.Border | None = ..., input_hints: Gtk._InputHintsValueType = ..., input_purpose: Gtk._InputPurposeValueType = ..., invisible_char: int = ..., invisible_char_set: bool = ..., max_length: int = ..., max_width_chars: int = ..., overwrite_mode: bool = ..., placeholder_text: str | None = ..., populate_all: bool = ..., primary_icon_activatable: bool = ..., primary_icon_gicon: Gio.Icon | None = ..., primary_icon_name: str | None = ..., primary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., primary_icon_sensitive: bool = ..., primary_icon_stock: str | None = ..., primary_icon_tooltip_markup: str | None = ..., primary_icon_tooltip_text: str | None = ..., progress_fraction: float = ..., progress_pulse_step: float = ..., secondary_icon_activatable: bool = ..., secondary_icon_gicon: Gio.Icon | None = ..., secondary_icon_name: str | None = ..., secondary_icon_pixbuf: GdkPixbuf.Pixbuf | None = ..., secondary_icon_sensitive: bool = ..., secondary_icon_stock: str | None = ..., secondary_icon_tooltip_markup: str | None = ..., secondary_icon_tooltip_text: str | None = ..., shadow_type: Gtk._ShadowTypeValueType = ..., show_emoji_icon: bool = ..., tabs: Pango.TabArray = ..., text: str = ..., truncate_multiline: bool = ..., visibility: bool = ..., width_chars: int = ..., xalign: float = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_constrain_drag(self) -> bool: ...
    def get_gamma(self) -> float: ...
    def get_label(self) -> str: ...
    def get_mnemonic_keyval(self) -> int: ...
    def get_scale_limits(self, lower: float, upper: float) -> bool: ...
    @classmethod
    def new(cls, adjustment: Gtk.Adjustment, label: str, digits: int) -> SpinScale: ...
    def set_constrain_drag(self, constrain: bool) -> None: ...
    def set_gamma(self, gamma: float) -> None: ...
    def set_label(self, label: str) -> None: ...
    def set_scale_limits(self, lower: float, upper: float) -> None: ...
    def unset_scale_limits(self) -> None: ...
class SpinScaleClass(_gi.Struct):
    """
    :Constructors:

    ::

        SpinScaleClass()
    """
    @property
    def parent_class(self) -> SpinButtonClass: ...
class StringComboBox(Gtk.ComboBox):
    """
    :Constructors:

    ::

        StringComboBox(**properties)
        new(model:Gtk.TreeModel, id_column:int, label_column:int) -> Gtk.Widget

    Object GimpStringComboBox

    Properties from GimpStringComboBox:
      id-column -> gint: ID Column
        The model column that holds the ID
      label-column -> gint: Label Column
        The model column that holds the label
      ellipsize -> PangoEllipsizeMode: Ellipsize
        Ellipsize mode for the text cell renderer
      value -> gchararray: Value
        Value of active item

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ComboBox.Props):
        @property
        def ellipsize(self) -> Pango.EllipsizeMode: ...
        @ellipsize.setter
        def ellipsize(self, value: Pango._EllipsizeModeValueType) -> None: ...
        @property
        def id_column(self) -> int: ...
        @property
        def label_column(self) -> int: ...
        value: str | None
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> Gtk.ComboBox: ...
    def __init__(self, *, ellipsize: Pango._EllipsizeModeValueType = ..., id_column: int = ..., label_column: int = ..., value: str | None = ..., editing_canceled: bool = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_active(self) -> str: ...
    @classmethod
    def new(cls, model: Gtk.TreeModel, id_column: int, label_column: int) -> StringComboBox: ...
    def set_active(self, id: str) -> bool: ...
    def set_sensitivity(self, func: Callable[[str, Unpack[_DataTs]], bool], *data: Unpack[_DataTs]) -> None: ...
class StringComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        StringComboBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.ComboBoxClass: ...
class UnitComboBox(Gtk.ComboBox):
    """
    :Constructors:

    ::

        UnitComboBox(**properties)
        new() -> Gtk.Widget
        new_with_model(model:GimpUi.UnitStore) -> Gtk.Widget

    Object GimpUnitComboBox

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkComboBox:
      changed ()
      move-active (GtkScrollType)
      popup ()
      popdown () -> gboolean
      format-entry-text (gchararray) -> gchararray

    Properties from GtkComboBox:
      model -> GtkTreeModel: ComboBox model
        The model for the combo box
      wrap-width -> gint: Wrap width
        Wrap width for laying out the items in a grid
      row-span-column -> gint: Row span column
        TreeModel column containing the row span values
      column-span-column -> gint: Column span column
        TreeModel column containing the column span values
      active -> gint: Active item
        The item which is currently active
      add-tearoffs -> gboolean: Add tearoffs to menus
        Whether dropdowns should have a tearoff menu item
      tearoff-title -> gchararray: Tearoff Title
        A title that may be displayed by the window manager when the popup is torn-off
      has-frame -> gboolean: Has Frame
        Whether the combo box draws a frame around the child
      popup-shown -> gboolean: Popup shown
        Whether the combo's dropdown is shown
      button-sensitivity -> GtkSensitivityType: Button Sensitivity
        Whether the dropdown button is sensitive when the model is empty
      has-entry -> gboolean: Has Entry
        Whether combo box has an entry
      entry-text-column -> gint: Entry Text Column
        The column in the combo box's model to associate with strings from the entry if the combo was created with #GtkComboBox:has-entry = %TRUE
      popup-fixed-width -> gboolean: Popup Fixed Width
        Whether the popup's width should be a fixed width matching the allocated width of the combo box
      id-column -> gint: ID Column
        The column in the combo box's model that provides string IDs for the values in the model
      active-id -> gchararray: Active id
        The value of the id column for the active row
      cell-area -> GtkCellArea: Cell Area
        The GtkCellArea used to layout cells

    Signals from GtkCellEditable:
      editing-done ()
      remove-widget ()

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(Gtk.ComboBox.Props):
        editing_canceled: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, editing_canceled: bool = ..., active: int = ..., active_id: str | None = ..., add_tearoffs: bool = ..., button_sensitivity: Gtk._SensitivityTypeValueType = ..., cell_area: Gtk.CellArea | None = ..., column_span_column: int = ..., entry_text_column: int = ..., has_entry: bool = ..., has_frame: bool = ..., id_column: int = ..., model: Gtk.TreeModel | None = ..., popup_fixed_width: bool = ..., row_span_column: int = ..., tearoff_title: str | None = ..., wrap_width: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_active(self) -> Gimp.Unit: ...
    @classmethod
    def new(cls) -> UnitComboBox: ...
    @classmethod
    def new_with_model(cls, model: UnitStore) -> UnitComboBox: ...
    def set_active(self, unit: Gimp.Unit) -> None: ...
class UnitComboBoxClass(_gi.Struct):
    """
    :Constructors:

    ::

        UnitComboBoxClass()
    """
    @property
    def parent_class(self) -> Gtk.ComboBoxClass: ...
class UnitStore(GObject.Object, Gtk.TreeModel):
    """
    :Constructors:

    ::

        UnitStore(**properties)
        new(num_values:int) -> GimpUi.UnitStore

    Object GimpUnitStore

    Properties from GimpUnitStore:
      num-values -> gint: Num Values
        The number of values this store provides
      has-pixels -> gboolean: Has Pixels
        Whether the store has GIMP_UNIT_PIXELS
      has-percent -> gboolean: Has Percent
        Whether the store has GIMP_UNIT_PERCENT
      short-format -> gchararray: Short Format
        Format string for a short label
      long-format -> gchararray: Long Format
        Format string for a long label

    Signals from GtkTreeModel:
      row-changed (GtkTreePath, GtkTreeIter)
      row-inserted (GtkTreePath, GtkTreeIter)
      row-has-child-toggled (GtkTreePath, GtkTreeIter)
      row-deleted (GtkTreePath)
      rows-reordered (GtkTreePath, GtkTreeIter, gpointer)

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        has_percent: bool
        has_pixels: bool
        long_format: str | None
        @property
        def num_values(self) -> int: ...
        short_format: str | None
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> GObject.Object: ...
    def __init__(self, *, has_percent: bool = ..., has_pixels: bool = ..., long_format: str | None = ..., num_values: int = ..., short_format: str | None = ...) -> None: ...
    def get_has_percent(self) -> bool: ...
    def get_has_pixels(self) -> bool: ...
    def get_nth_value(self, unit: Gimp.Unit, index: int) -> float: ...
    @classmethod
    def new(cls, num_values: int) -> UnitStore: ...
    def set_has_percent(self, has_percent: bool) -> None: ...
    def set_has_pixels(self, has_pixels: bool) -> None: ...
    def set_pixel_value(self, index: int, value: float) -> None: ...
    def set_resolution(self, index: int, resolution: float) -> None: ...
class UnitStoreClass(_gi.Struct):
    """
    :Constructors:

    ::

        UnitStoreClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class VectorLoadProcedureDialog(ProcedureDialog):
    """
    :Constructors:

    ::

        VectorLoadProcedureDialog(**properties)
        new(procedure:Gimp.VectorLoadProcedure, config:Gimp.ProcedureConfig, extracted_data:Gimp.VectorLoadData=None, file:Gio.File=None) -> Gtk.Widget

    Object GimpVectorLoadProcedureDialog

    Properties from GimpProcedureDialog:
      procedure -> GimpProcedure: Procedure
        The GimpProcedure this dialog is used with
      config -> GimpProcedureConfig: Config
        The GimpProcedureConfig this dialog is editing

    Properties from GimpDialog:
      help-func -> gpointer: Help Func
        The help function to call when F1 is hit
      help-id -> gchararray: Help ID
        The help ID to pass to help-func
      parent -> GtkWidget: Parent
        The dialog's parent widget

    Signals from GtkDialog:
      response (gint)
      close ()

    Properties from GtkDialog:
      use-header-bar -> gint: Use Header Bar
        Use Header Bar for actions.

    Signals from GtkWindow:
      keys-changed ()
      set-focus (GtkWidget)
      activate-focus ()
      activate-default ()
      enable-debugging (gboolean) -> gboolean

    Properties from GtkWindow:
      type -> GtkWindowType: Window Type
        The type of the window
      title -> gchararray: Window Title
        The title of the window
      role -> gchararray: Window Role
        Unique identifier for the window to be used when restoring a session
      resizable -> gboolean: Resizable
        If TRUE, users can resize the window
      modal -> gboolean: Modal
        If TRUE, the window is modal (other windows are not usable while this one is up)
      window-position -> GtkWindowPosition: Window Position
        The initial position of the window
      default-width -> gint: Default Width
        The default width of the window, used when initially showing the window
      default-height -> gint: Default Height
        The default height of the window, used when initially showing the window
      destroy-with-parent -> gboolean: Destroy with Parent
        If this window should be destroyed when the parent is destroyed
      hide-titlebar-when-maximized -> gboolean: Hide the titlebar during maximization
        If this window's titlebar should be hidden when the window is maximized
      icon -> GdkPixbuf: Icon
        Icon for this window
      icon-name -> gchararray: Icon Name
        Name of the themed icon for this window
      screen -> GdkScreen: Screen
        The screen where this window will be displayed
      type-hint -> GdkWindowTypeHint: Type hint
        Hint to help the desktop environment understand what kind of window this is and how to treat it.
      skip-taskbar-hint -> gboolean: Skip taskbar
        TRUE if the window should not be in the task bar.
      skip-pager-hint -> gboolean: Skip pager
        TRUE if the window should not be in the pager.
      urgency-hint -> gboolean: Urgent
        TRUE if the window should be brought to the user's attention.
      accept-focus -> gboolean: Accept focus
        TRUE if the window should receive the input focus.
      focus-on-map -> gboolean: Focus on map
        TRUE if the window should receive the input focus when mapped.
      decorated -> gboolean: Decorated
        Whether the window should be decorated by the window manager
      deletable -> gboolean: Deletable
        Whether the window frame should have a close button
      gravity -> GdkGravity: Gravity
        The window gravity of the window
      transient-for -> GtkWindow: Transient for Window
        The transient parent of the dialog
      attached-to -> GtkWidget: Attached to Widget
        The widget where the window is attached
      has-resize-grip -> gboolean: Resize grip
        Specifies whether the window should have a resize grip
      resize-grip-visible -> gboolean: Resize grip is visible
        Specifies whether the window's resize grip is visible.
      application -> GtkApplication: GtkApplication
        The GtkApplication for the window
      is-active -> gboolean: Is Active
        Whether the toplevel is the current active window
      has-toplevel-focus -> gboolean: Focus in Toplevel
        Whether the input focus is within this GtkWindow
      startup-id -> gchararray: Startup ID
        Unique startup identifier for the window used by startup-notification
      mnemonics-visible -> gboolean: Mnemonics Visible
        Whether mnemonics are currently visible in this window
      focus-visible -> gboolean: Focus Visible
        Whether focus rectangles are currently visible in this window
      is-maximized -> gboolean: Is maximized
        Whether the window is maximized

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    def __init__(self, *, config: Gimp.ProcedureConfig | None = ..., procedure: Gimp.Procedure | None = ..., help_func: int | Any | None = ..., help_id: str | None = ..., parent: Gtk.Widget | None = ..., use_header_bar: int = ..., accept_focus: bool = ..., application: Gtk.Application | None = ..., attached_to: Gtk.Widget | None = ..., decorated: bool = ..., default_height: int = ..., default_width: int = ..., deletable: bool = ..., destroy_with_parent: bool = ..., focus_on_map: bool = ..., focus_visible: bool = ..., gravity: Gdk._GravityValueType = ..., has_resize_grip: bool = ..., hide_titlebar_when_maximized: bool = ..., icon: GdkPixbuf.Pixbuf | None = ..., icon_name: str | None = ..., mnemonics_visible: bool = ..., modal: bool = ..., resizable: bool = ..., role: str = ..., screen: Gdk.Screen = ..., skip_pager_hint: bool = ..., skip_taskbar_hint: bool = ..., startup_id: str = ..., title: str = ..., transient_for: Gtk.Window | None = ..., type: Gtk._WindowTypeValueType = ..., type_hint: Gdk._WindowTypeHintValueType = ..., urgency_hint: bool = ..., window_position: Gtk._WindowPositionValueType = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    @classmethod
    def new(cls, procedure: Gimp.VectorLoadProcedure, config: Gimp.ProcedureConfig, extracted_data: Gimp.VectorLoadData | None = None, file: Gio.File | None = None) -> VectorLoadProcedureDialog: ...
class VectorLoadProcedureDialogClass(_gi.Struct):
    """
    :Constructors:

    ::

        VectorLoadProcedureDialogClass()
    """
    @property
    def parent_class(self) -> ProcedureDialogClass: ...
class ZoomModel(GObject.Object):
    """
    :Constructors:

    ::

        ZoomModel(**properties)
        new() -> GimpUi.ZoomModel

    Object GimpZoomModel

    Signals from GimpZoomModel:
      zoomed (gdouble, gdouble)

    Properties from GimpZoomModel:
      value -> gdouble: Value
        Zoom factor
      minimum -> gdouble: Minimum
        Lower limit for the zoom factor
      maximum -> gdouble: Maximum
        Upper limit for the zoom factor
      fraction -> gchararray: Fraction
        The zoom factor expressed as a fraction
      percentage -> gchararray: Percentage
        The zoom factor expressed as a percentage

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        @property
        def fraction(self) -> str: ...
        maximum: float
        minimum: float
        @property
        def percentage(self) -> str | None: ...
        value: float
    @property
    def props(self) -> Props: ...
    def __init__(self, *, maximum: float = ..., minimum: float = ..., value: float = ...) -> None: ...
    def get_factor(self) -> float: ...
    def get_fraction(self) -> tuple[int, int]: ...
    @classmethod
    def new(cls) -> ZoomModel: ...
    def set_range(self, min: float, max: float) -> None: ...
    def zoom(self, zoom_type: _ZoomTypeValueType, scale: float) -> None: ...
    @staticmethod
    def zoom_step(zoom_type: _ZoomTypeValueType, scale: float, delta: float) -> float: ...
class ZoomModelClass(_gi.Struct):
    """
    :Constructors:

    ::

        ZoomModelClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class ZoomPreview(ScrolledPreview):
    """
    :Constructors:

    ::

        ZoomPreview(**properties)
        new_from_drawable(drawable:Gimp.Drawable) -> Gtk.Widget
        new_with_model_from_drawable(drawable:Gimp.Drawable, model:GimpUi.ZoomModel) -> Gtk.Widget

    Object GimpZoomPreview

    Properties from GimpZoomPreview:
      drawable -> GimpDrawable: Drawable
        The drawable this preview is attached to
      model -> GimpZoomModel: Model
        The zoom preview's GimpZoomModel

    Signals from GimpPreview:
      invalidated ()

    Properties from GimpPreview:
      update -> gboolean: Update
        Whether the preview should update automatically

    Properties from GtkBox:
      spacing -> gint: Spacing
        The amount of space between children
      homogeneous -> gboolean: Homogeneous
        Whether the children should all be the same size
      baseline-position -> GtkBaselinePosition: Baseline position
        The position of the baseline aligned widgets if extra space is available

    Signals from GtkContainer:
      add (GtkWidget)
      remove (GtkWidget)
      check-resize ()
      set-focus-child (GtkWidget)

    Properties from GtkContainer:
      border-width -> guint: Border width
        The width of the empty border outside the containers children
      resize-mode -> GtkResizeMode: Resize mode
        Specify how resize events are handled
      child -> GtkWidget: Child
        Can be used to add a new child to the container

    Signals from GtkWidget:
      composited-changed ()
      event (GdkEvent) -> gboolean
      direction-changed (GtkTextDirection)
      state-changed (GtkStateType)
      destroy ()
      show ()
      hide ()
      map ()
      unmap ()
      realize ()
      unrealize ()
      size-allocate (GdkRectangle)
      state-flags-changed (GtkStateFlags)
      parent-set (GtkWidget)
      hierarchy-changed (GtkWidget)
      style-set (GtkStyle)
      style-updated ()
      grab-notify (gboolean)
      child-notify (GParam)
      draw (CairoContext) -> gboolean
      mnemonic-activate (gboolean) -> gboolean
      grab-focus ()
      focus (GtkDirectionType) -> gboolean
      move-focus (GtkDirectionType)
      keynav-failed (GtkDirectionType) -> gboolean
      event-after (GdkEvent)
      button-press-event (GdkEvent) -> gboolean
      button-release-event (GdkEvent) -> gboolean
      touch-event (GdkEvent) -> gboolean
      scroll-event (GdkEvent) -> gboolean
      motion-notify-event (GdkEvent) -> gboolean
      delete-event (GdkEvent) -> gboolean
      destroy-event (GdkEvent) -> gboolean
      key-press-event (GdkEvent) -> gboolean
      key-release-event (GdkEvent) -> gboolean
      enter-notify-event (GdkEvent) -> gboolean
      leave-notify-event (GdkEvent) -> gboolean
      configure-event (GdkEvent) -> gboolean
      focus-in-event (GdkEvent) -> gboolean
      focus-out-event (GdkEvent) -> gboolean
      map-event (GdkEvent) -> gboolean
      unmap-event (GdkEvent) -> gboolean
      property-notify-event (GdkEvent) -> gboolean
      selection-clear-event (GdkEvent) -> gboolean
      selection-request-event (GdkEvent) -> gboolean
      selection-notify-event (GdkEvent) -> gboolean
      selection-received (GtkSelectionData, guint)
      selection-get (GtkSelectionData, guint, guint)
      proximity-in-event (GdkEvent) -> gboolean
      proximity-out-event (GdkEvent) -> gboolean
      drag-leave (GdkDragContext, guint)
      drag-begin (GdkDragContext)
      drag-end (GdkDragContext)
      drag-data-delete (GdkDragContext)
      drag-failed (GdkDragContext, GtkDragResult) -> gboolean
      drag-motion (GdkDragContext, gint, gint, guint) -> gboolean
      drag-drop (GdkDragContext, gint, gint, guint) -> gboolean
      drag-data-get (GdkDragContext, GtkSelectionData, guint, guint)
      drag-data-received (GdkDragContext, gint, gint, GtkSelectionData, guint, guint)
      visibility-notify-event (GdkEvent) -> gboolean
      window-state-event (GdkEvent) -> gboolean
      damage-event (GdkEvent) -> gboolean
      grab-broken-event (GdkEvent) -> gboolean
      query-tooltip (gint, gint, gboolean, GtkTooltip) -> gboolean
      popup-menu () -> gboolean
      show-help (GtkWidgetHelpType) -> gboolean
      accel-closures-changed ()
      screen-changed (GdkScreen)
      can-activate-accel (guint) -> gboolean

    Properties from GtkWidget:
      name -> gchararray: Widget name
        The name of the widget
      parent -> GtkContainer: Parent widget
        The parent widget of this widget. Must be a Container widget
      width-request -> gint: Width request
        Override for width request of the widget, or -1 if natural request should be used
      height-request -> gint: Height request
        Override for height request of the widget, or -1 if natural request should be used
      visible -> gboolean: Visible
        Whether the widget is visible
      sensitive -> gboolean: Sensitive
        Whether the widget responds to input
      app-paintable -> gboolean: Application paintable
        Whether the application will paint directly on the widget
      can-focus -> gboolean: Can focus
        Whether the widget can accept the input focus
      has-focus -> gboolean: Has focus
        Whether the widget has the input focus
      is-focus -> gboolean: Is focus
        Whether the widget is the focus widget within the toplevel
      focus-on-click -> gboolean: Focus on click
        Whether the widget should grab focus when it is clicked with the mouse
      can-default -> gboolean: Can default
        Whether the widget can be the default widget
      has-default -> gboolean: Has default
        Whether the widget is the default widget
      receives-default -> gboolean: Receives default
        If TRUE, the widget will receive the default action when it is focused
      composite-child -> gboolean: Composite child
        Whether the widget is part of a composite widget
      style -> GtkStyle: Style
        The style of the widget, which contains information about how it will look (colors etc)
      events -> GdkEventMask: Events
        The event mask that decides what kind of GdkEvents this widget gets
      no-show-all -> gboolean: No show all
        Whether gtk_widget_show_all() should not affect this widget
      has-tooltip -> gboolean: Has tooltip
        Whether this widget has a tooltip
      tooltip-markup -> gchararray: Tooltip markup
        The contents of the tooltip for this widget
      tooltip-text -> gchararray: Tooltip Text
        The contents of the tooltip for this widget
      window -> GdkWindow: Window
        The widget's window if it is realized
      opacity -> gdouble: Opacity for Widget
        The opacity of the widget, from 0 to 1
      double-buffered -> gboolean: Double Buffered
        Whether the widget is double buffered
      halign -> GtkAlign: Horizontal Alignment
        How to position in extra horizontal space
      valign -> GtkAlign: Vertical Alignment
        How to position in extra vertical space
      margin-left -> gint: Margin on Left
        Pixels of extra space on the left side
      margin-right -> gint: Margin on Right
        Pixels of extra space on the right side
      margin-start -> gint: Margin on Start
        Pixels of extra space on the start
      margin-end -> gint: Margin on End
        Pixels of extra space on the end
      margin-top -> gint: Margin on Top
        Pixels of extra space on the top side
      margin-bottom -> gint: Margin on Bottom
        Pixels of extra space on the bottom side
      margin -> gint: All Margins
        Pixels of extra space on all four sides
      hexpand -> gboolean: Horizontal Expand
        Whether widget wants more horizontal space
      vexpand -> gboolean: Vertical Expand
        Whether widget wants more vertical space
      hexpand-set -> gboolean: Horizontal Expand Set
        Whether to use the hexpand property
      vexpand-set -> gboolean: Vertical Expand Set
        Whether to use the vexpand property
      expand -> gboolean: Expand Both
        Whether widget wants to expand in both directions
      scale-factor -> gint: Scale factor
        The scaling factor of the window

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(ScrolledPreview.Props):
        @property
        def drawable(self) -> Gimp.Drawable: ...
        @property
        def model(self) -> ZoomModel: ...
        @property
        def orientation(self) -> Gtk.Orientation: ...
        @orientation.setter
        def orientation(self, value: Gtk._OrientationValueType) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, drawable: Gimp.Drawable | None = ..., model: ZoomModel | None = ..., orientation: Gtk._OrientationValueType = ..., update: bool = ..., baseline_position: Gtk._BaselinePositionValueType = ..., homogeneous: bool = ..., spacing: int = ..., border_width: int = ..., child: Gtk.Widget | None = ..., resize_mode: Gtk._ResizeModeValueType = ..., app_paintable: bool = ..., can_default: bool = ..., can_focus: bool = ..., double_buffered: bool = ..., events: Gdk._EventMaskValueType = ..., expand: bool = ..., focus_on_click: bool = ..., halign: Gtk._AlignValueType = ..., has_default: bool = ..., has_focus: bool = ..., has_tooltip: bool = ..., height_request: int = ..., hexpand: bool = ..., hexpand_set: bool = ..., is_focus: bool = ..., margin: int = ..., margin_bottom: int = ..., margin_end: int = ..., margin_left: int = ..., margin_right: int = ..., margin_start: int = ..., margin_top: int = ..., name: str = ..., no_show_all: bool = ..., opacity: float = ..., parent: Gtk.Container = ..., receives_default: bool = ..., sensitive: bool = ..., style: Gtk.Style | None = ..., tooltip_markup: str | None = ..., tooltip_text: str | None = ..., valign: Gtk._AlignValueType = ..., vexpand: bool = ..., vexpand_set: bool = ..., visible: bool = ..., width_request: int = ...) -> None: ...
    def get_drawable(self) -> Gimp.Drawable: ...
    def get_factor(self) -> float: ...
    def get_model(self) -> ZoomModel: ...
    def get_source(self) -> tuple[bytes, int, int, int]: ...
    @classmethod
    def new_from_drawable(cls, drawable: Gimp.Drawable) -> ZoomPreview: ...
    @classmethod
    def new_with_model_from_drawable(cls, drawable: Gimp.Drawable, model: ZoomModel) -> ZoomPreview: ...
class ZoomPreviewClass(_gi.Struct):
    """
    :Constructors:

    ::

        ZoomPreviewClass()
    """
    @property
    def parent_class(self) -> ScrolledPreviewClass: ...

class AspectType(GObject.GEnum):
    LANDSCAPE = 2
    PORTRAIT = 1
    SQUARE = 0
_AspectTypeLiteralType: TypeAlias = Literal['GIMP_ASPECT_LANDSCAPE', 'GIMP_ASPECT_PORTRAIT', 'GIMP_ASPECT_SQUARE', 'landscape', 'portrait', 'square']
_AspectTypeValueType: TypeAlias = AspectType | _AspectTypeLiteralType
class ChainPosition(GObject.GEnum):
    BOTTOM = 2
    LEFT = 1
    RIGHT = 3
    TOP = 0
_ChainPositionLiteralType: TypeAlias = Literal['GIMP_CHAIN_BOTTOM', 'GIMP_CHAIN_LEFT', 'GIMP_CHAIN_RIGHT', 'GIMP_CHAIN_TOP', 'bottom', 'left', 'right', 'top']
_ChainPositionValueType: TypeAlias = ChainPosition | _ChainPositionLiteralType
class ColorAreaType(GObject.GEnum):
    FLAT = 0
    LARGE_CHECKS = 2
    SMALL_CHECKS = 1
_ColorAreaTypeLiteralType: TypeAlias = Literal['GIMP_COLOR_AREA_FLAT', 'GIMP_COLOR_AREA_LARGE_CHECKS', 'GIMP_COLOR_AREA_SMALL_CHECKS', 'flat', 'large-checks', 'small-checks']
_ColorAreaTypeValueType: TypeAlias = ColorAreaType | _ColorAreaTypeLiteralType
class ColorSelectorChannel(GObject.GEnum):
    ALPHA = 6
    BLUE = 5
    GREEN = 4
    HUE = 0
    LCH_CHROMA = 8
    LCH_HUE = 9
    LCH_LIGHTNESS = 7
    RED = 3
    SATURATION = 1
    VALUE = 2
_ColorSelectorChannelLiteralType: TypeAlias = Literal['GIMP_COLOR_SELECTOR_ALPHA', 'GIMP_COLOR_SELECTOR_BLUE', 'GIMP_COLOR_SELECTOR_GREEN', 'GIMP_COLOR_SELECTOR_HUE', 'GIMP_COLOR_SELECTOR_LCH_CHROMA', 'GIMP_COLOR_SELECTOR_LCH_HUE', 'GIMP_COLOR_SELECTOR_LCH_LIGHTNESS', 'GIMP_COLOR_SELECTOR_RED', 'GIMP_COLOR_SELECTOR_SATURATION', 'GIMP_COLOR_SELECTOR_VALUE', 'alpha', 'blue', 'green', 'hue', 'lch-chroma', 'lch-hue', 'lch-lightness', 'red', 'saturation', 'value']
_ColorSelectorChannelValueType: TypeAlias = ColorSelectorChannel | _ColorSelectorChannelLiteralType
class ColorSelectorModel(GObject.GEnum):
    HSV = 2
    LCH = 1
    RGB = 0
_ColorSelectorModelLiteralType: TypeAlias = Literal['GIMP_COLOR_SELECTOR_MODEL_HSV', 'GIMP_COLOR_SELECTOR_MODEL_LCH', 'GIMP_COLOR_SELECTOR_MODEL_RGB', 'hsv', 'lch', 'rgb']
_ColorSelectorModelValueType: TypeAlias = ColorSelectorModel | _ColorSelectorModelLiteralType
class IntComboBoxLayout(GObject.GEnum):
    ABBREVIATED = 1
    FULL = 2
    ICON_ONLY = 0
_IntComboBoxLayoutLiteralType: TypeAlias = Literal['GIMP_INT_COMBO_BOX_LAYOUT_ABBREVIATED', 'GIMP_INT_COMBO_BOX_LAYOUT_FULL', 'GIMP_INT_COMBO_BOX_LAYOUT_ICON_ONLY', 'abbreviated', 'full', 'icon-only']
_IntComboBoxLayoutValueType: TypeAlias = IntComboBoxLayout | _IntComboBoxLayoutLiteralType
class IntStoreColumns(IntEnum):
    ABBREV = 2
    ICON_NAME = 3
    LABEL = 1
    NUM_COLUMNS = 6
    PIXBUF = 4
    USER_DATA = 5
    VALUE = 0
class PageSelectorTarget(GObject.GEnum):
    IMAGES = 1
    LAYERS = 0
_PageSelectorTargetLiteralType: TypeAlias = Literal['GIMP_PAGE_SELECTOR_TARGET_IMAGES', 'GIMP_PAGE_SELECTOR_TARGET_LAYERS', 'images', 'layers']
_PageSelectorTargetValueType: TypeAlias = PageSelectorTarget | _PageSelectorTargetLiteralType
class SizeEntryUpdatePolicy(GObject.GEnum):
    NONE = 0
    RESOLUTION = 2
    SIZE = 1
_SizeEntryUpdatePolicyLiteralType: TypeAlias = Literal['GIMP_SIZE_ENTRY_UPDATE_NONE', 'GIMP_SIZE_ENTRY_UPDATE_RESOLUTION', 'GIMP_SIZE_ENTRY_UPDATE_SIZE', 'none', 'resolution', 'size']
_SizeEntryUpdatePolicyValueType: TypeAlias = SizeEntryUpdatePolicy | _SizeEntryUpdatePolicyLiteralType
class WidgetsError(IntEnum):
    WIDGETS_PARSE_ERROR = 0
class ZoomType(GObject.GEnum):
    IN = 0
    OUT = 1
_ZoomTypeLiteralType: TypeAlias = Literal['GIMP_ZOOM_IN', 'GIMP_ZOOM_OUT', 'in', 'out']
_ZoomTypeValueType: TypeAlias = ZoomType | _ZoomTypeLiteralType

