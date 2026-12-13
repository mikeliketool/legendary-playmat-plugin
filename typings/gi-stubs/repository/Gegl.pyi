from typing import Final
from gi.repository import Babl
from typing import Any
from collections.abc import Sequence
from typing_extensions import Unpack
from collections.abc import Callable
from gi.repository import GObject
from typing import type_check_only
from gi import _gi
from gi.repository import GLib
from typing import Protocol
from typing_extensions import Never
from typing import TypeAlias
from typing import Literal
from enum import IntFlag
from enum import IntEnum
from typing_extensions import TypeVarTuple
_DataTs = TypeVarTuple("_DataTs", default=Unpack[tuple[()]])



AUTO_ROWSTRIDE: Final[int]
CH_BACK_CENTER: Final[int]
CH_BACK_LEFT: Final[int]
CH_BACK_RIGHT: Final[int]
CH_FRONT_CENTER: Final[int]
CH_FRONT_LEFT: Final[int]
CH_FRONT_LEFT_OF_CENTER: Final[int]
CH_FRONT_RIGHT: Final[int]
CH_FRONT_RIGHT_OF_CENTER: Final[int]
CH_LAYOUT_2POINT1: Final[int]
CH_LAYOUT_2_1: Final[int]
CH_LAYOUT_2_2: Final[int]
CH_LAYOUT_3POINT1: Final[int]
CH_LAYOUT_4POINT0: Final[int]
CH_LAYOUT_4POINT1: Final[int]
CH_LAYOUT_5POINT0: Final[int]
CH_LAYOUT_5POINT0_BACK: Final[int]
CH_LAYOUT_5POINT1: Final[int]
CH_LAYOUT_5POINT1_BACK: Final[int]
CH_LAYOUT_6POINT0: Final[int]
CH_LAYOUT_6POINT0_FRONT: Final[int]
CH_LAYOUT_6POINT1: Final[int]
CH_LAYOUT_6POINT1_BACK: Final[int]
CH_LAYOUT_6POINT1_FRONT: Final[int]
CH_LAYOUT_7POINT0: Final[int]
CH_LAYOUT_7POINT0_FRONT: Final[int]
CH_LAYOUT_7POINT1: Final[int]
CH_LAYOUT_7POINT1_WIDE: Final[int]
CH_LAYOUT_7POINT1_WIDE_BACK: Final[int]
CH_LAYOUT_HEXADECAGONAL: Final[int]
CH_LAYOUT_HEXAGONAL: Final[int]
CH_LAYOUT_NATIVE: Final[int]
CH_LAYOUT_OCTAGONAL: Final[int]
CH_LAYOUT_QUAD: Final[int]
CH_LAYOUT_STEREO: Final[int]
CH_LAYOUT_STEREO_DOWNMIX: Final[int]
CH_LAYOUT_SURROUND: Final[int]
CH_LOW_FREQUENCY: Final[int]
CH_LOW_FREQUENCY_2: Final[int]
CH_SIDE_LEFT: Final[int]
CH_SIDE_RIGHT: Final[int]
CH_STEREO_LEFT: Final[int]
CH_STEREO_RIGHT: Final[int]
CH_SURROUND_DIRECT_LEFT: Final[int]
CH_SURROUND_DIRECT_RIGHT: Final[int]
CH_TOP_BACK_CENTER: Final[int]
CH_TOP_BACK_LEFT: Final[int]
CH_TOP_BACK_RIGHT: Final[int]
CH_TOP_CENTER: Final[int]
CH_TOP_FRONT_CENTER: Final[int]
CH_TOP_FRONT_LEFT: Final[int]
CH_TOP_FRONT_RIGHT: Final[int]
CH_WIDE_LEFT: Final[int]
CH_WIDE_RIGHT: Final[int]
FLOAT_EPSILON: Final[float]
LOOKUP_MAX_ENTRIES: Final[int]
MAJOR_VERSION: Final[int]
MAX_AUDIO_CHANNELS: Final[int]
MICRO_VERSION: Final[int]
MINOR_VERSION: Final[int]
PARAM_NO_VALIDATE: Final[int]

def babl_variant(format: Babl.Object, variant: _BablVariantValueType) -> Babl.Object: ...
def cl_disable() -> None: ...
def cl_init() -> bool: ...
def cl_is_accelerated() -> bool: ...
def config() -> Config: ...
def create_chain(ops: str, op_start: Node, op_end: Node, time: float, rel_dim: int, path_root: str) -> None: ...
def create_chain_argv(ops: str, op_start: Node, op_end: Node, time: float, rel_dim: int, path_root: str) -> None: ...
def exit() -> None: ...
def format(format_name: str) -> Any | None: ...
def format_get_name(format: Any) -> str | None: ...
def get_version() -> tuple[int, int, int]: ...
def graph_dump_outputs(node: Node) -> None: ...
def graph_dump_request(node: Node, roi: Rectangle) -> None: ...
def has_operation(operation_type: str) -> bool: ...
def init(argv: Sequence[str] | None = None) -> list[str]: ...
def is_main_thread() -> bool: ...
def list_operations() -> list[str]: ...
def load_module_directory(path: str) -> None: ...
def parallel_distribute(max_n: int, func: Callable[[int, int, Unpack[_DataTs]], None], *user_data: Unpack[_DataTs]) -> None: ...
def parallel_distribute_area(area: Rectangle, thread_cost: float, split_strategy: SplitStrategy, func: Callable[[Rectangle, Unpack[_DataTs]], None], *user_data: Unpack[_DataTs]) -> None: ...
def parallel_distribute_range(size: int, thread_cost: float, func: Callable[[int, int, Unpack[_DataTs]], None], *user_data: Unpack[_DataTs]) -> None: ...
def param_spec_audio_fragment(name: str, nick: str, blurb: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_color(name: str, nick: str, blurb: str, default_color: Color, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_color_from_string(name: str, nick: str, blurb: str, default_color_string: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_color_get_default(self: GObject.ParamSpec) -> Color: ...
def param_spec_curve(name: str, nick: str, blurb: str, default_curve: Curve, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_double(name: str, nick: str, blurb: str, minimum: float, maximum: float, default_value: float, ui_minimum: float, ui_maximum: float, ui_gamma: float, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_enum(name: str, nick: str, blurb: str, enum_type: type[Any], default_value: int, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_file_path(name: str, nick: str, blurb: str, no_validate: bool, null_ok: bool, default_value: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_format(name: str, nick: str, blurb: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_get_property_key(pspec: GObject.ParamSpec, key_name: str) -> str: ...
def param_spec_int(name: str, nick: str, blurb: str, minimum: int, maximum: int, default_value: int, ui_minimum: int, ui_maximum: int, ui_gamma: float, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_path(name: str, nick: str, blurb: str, default_path: Path, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_seed(name: str, nick: str, blurb: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_set_property_key(pspec: GObject.ParamSpec, key_name: str, value: str) -> None: ...
def param_spec_string(name: str, nick: str, blurb: str, no_validate: bool, null_ok: bool, default_value: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def param_spec_uri(name: str, nick: str, blurb: str, no_validate: bool, null_ok: bool, default_value: str, flags: GObject.ParamFlags) -> GObject.ParamSpec: ...
def rectangle_infinite_plane() -> Rectangle: ...
def reset_stats() -> None: ...
def serialize(start: Node, end: Node, basepath: str, serialize_flags: SerializeFlag) -> str: ...
def stats() -> Stats: ...

class AudioFragment(GObject.Object):
    """
    :Constructors:

    ::

        AudioFragment(**properties)
        new(sample_rate:int, channels:int, channel_layout:int, max_samples:int) -> Gegl.AudioFragment

    Object GeglAudioFragment

    Properties from GeglAudioFragment:
      string -> gchararray: String
        A String representation of the GeglAudioFragment

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        string: str | None
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> GObject.Object: ...
    @property
    def data(self) -> list[float]: ...
    @property
    def priv(self) -> AudioFragmentPrivate: ...
    def __init__(self, *, string: str | None = ...) -> None: ...
    def get_channel_layout(self) -> int: ...
    def get_channels(self) -> int: ...
    def get_max_samples(self) -> int: ...
    def get_pos(self) -> int: ...
    def get_sample_count(self) -> int: ...
    def get_sample_rate(self) -> int: ...
    @classmethod
    def new(cls, sample_rate: int, channels: int, channel_layout: int, max_samples: int) -> AudioFragment: ...
    def set_channel_layout(self, channel_layout: int) -> None: ...
    def set_channels(self, channels: int) -> None: ...
    def set_max_samples(self, max_samples: int) -> None: ...
    def set_pos(self, pos: int) -> None: ...
    def set_sample_count(self, sample_count: int) -> None: ...
    def set_sample_rate(self, sample_rate: int) -> None: ...
class AudioFragmentClass(_gi.Struct):
    """
    :Constructors:

    ::

        AudioFragmentClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class AudioFragmentPrivate(_gi.Struct): ...
class Buffer(TileHandler):
    """
    :Constructors:

    ::

        Buffer(**properties)
        new(format_name:str, x:int, y:int, width:int, height:int) -> Gegl.Buffer
        new_for_backend(extent:Gegl.Rectangle, backend:Gegl.TileBackend) -> Gegl.Buffer

    Object GeglBuffer

    Signals from GeglBuffer:
      changed (GeglRectangle)

    Properties from GeglBuffer:
      x -> gint: x
        local origin's offset relative to source origin
      y -> gint: y
        local origin's offset relative to source origin
      width -> gint: width
        pixel width of buffer
      height -> gint: height
        pixel height of buffer
      shift-x -> gint: shift-x
    
      shift-y -> gint: shift-y
    
      abyss-x -> gint: abyss-x
    
      abyss-y -> gint: abyss-y
    
      abyss-width -> gint: abyss-width
        pixel width of abyss
      abyss-height -> gint: abyss-height
        pixel height of abyss
      tile-width -> gint: tile-width
        width of a tile
      tile-height -> gint: tile-height
        height of a tile
      format -> gpointer: format
        babl format
      px-size -> gint: pixel-size
        size of a single pixel in bytes.
      pixels -> gint: pixels
        total amount of pixels in image (width x height)
      path -> gchararray: Path
        URI to where the buffer is stored
      backend -> GeglTileBackend: backend
        A custom tile-backend instance to use
      initialized -> gboolean: initialized

    Properties from GeglTileHandler:
      source -> GObject: GeglBuffer
        The tilestore to be a facade for

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(TileHandler.Props):
        @property
        def abyss_height(self) -> int: ...
        @property
        def abyss_width(self) -> int: ...
        @property
        def abyss_x(self) -> int: ...
        @property
        def abyss_y(self) -> int: ...
        @property
        def backend(self) -> TileBackend | None: ...
        @property
        def format(self) -> int: ...
        @format.setter
        def format(self, value: int | Any | None) -> None: ...
        height: int
        @property
        def initialized(self) -> bool: ...
        @property
        def path(self) -> str | None: ...
        @property
        def pixels(self) -> int: ...
        @property
        def px_size(self) -> int: ...
        @property
        def shift_x(self) -> int: ...
        @property
        def shift_y(self) -> int: ...
        @property
        def tile_height(self) -> int: ...
        @property
        def tile_width(self) -> int: ...
        width: int
        x: int
        y: int
    @property
    def props(self) -> Props: ...
    def __init__(self, *, abyss_height: int = ..., abyss_width: int = ..., abyss_x: int = ..., abyss_y: int = ..., backend: TileBackend | None = ..., format: int | Any | None = ..., height: int = ..., initialized: bool = ..., path: str | None = ..., shift_x: int = ..., shift_y: int = ..., tile_height: int = ..., tile_width: int = ..., width: int = ..., x: int = ..., y: int = ..., source: GObject.Object = ...) -> None: ...
    def add_handler(self, handler: int | Any | None = None) -> None: ...
    def clear(self, roi: Rectangle) -> None: ...
    def copy(self, src_rect: Rectangle, repeat_mode: _AbyssPolicyValueType, dst: Buffer, dst_rect: Rectangle) -> None: ...
    def create_sub_buffer(self, extent: Rectangle) -> Buffer: ...
    def dup(self) -> Buffer: ...
    def flush(self) -> None: ...
    def flush_ext(self, rect: Rectangle) -> None: ...
    def freeze_changed(self) -> None: ...
    def get(self, rect: Rectangle, scale: float, format_name: str | None, repeat_mode: _AbyssPolicyValueType) -> bytes: ...
    def get_abyss(self) -> Rectangle: ...
    def get_extent(self) -> Rectangle: ...
    def linear_close(self, linear: int | Any | None = None) -> None: ...
    @staticmethod
    def load(path: str) -> Buffer: ...
    @classmethod
    def new(cls, format_name: str, x: int, y: int, width: int, height: int) -> Buffer: ...
    @classmethod
    def new_for_backend(cls, extent: Rectangle, backend: TileBackend) -> Buffer: ...
    @staticmethod
    def open(path: str) -> Buffer: ...
    def remove_handler(self, handler: int | Any | None = None) -> None: ...
    def sample_cleanup(self) -> None: ...
    def save(self, path: str, roi: Rectangle) -> None: ...
    def set(self, rect: Rectangle, format_name: str, src: Sequence[int]) -> None: ...
    def set_abyss(self, abyss: Rectangle) -> bool: ...
    def set_color(self, rect: Rectangle, color: Color) -> None: ...
    def set_color_from_pixel(self, rect: Rectangle, pixel: int | Any | None, pixel_format: Babl.Object) -> None: ...
    def set_extent(self, extent: Rectangle) -> bool: ...
    def set_pattern(self, rect: Rectangle, pattern: Buffer, x_offset: int, y_offset: int) -> None: ...
    def share_storage(self, buffer2: Buffer) -> bool: ...
    def signal_connect(self, detailed_signal: str, c_handler: Callable[[], None], *data: Unpack[_DataTs]) -> int: ...
    @staticmethod
    def swap_create_file(suffix: str | None = None) -> str | None: ...
    @staticmethod
    def swap_has_file(path: str) -> bool: ...
    @staticmethod
    def swap_remove_file(path: str) -> None: ...
    def thaw_changed(self) -> None: ...
class BufferIterator(_gi.Struct):
    """
    :Constructors:

    ::

        BufferIterator()
    """
    length: int
    priv: BufferIteratorPriv
    items: list[BufferIteratorItem]
class BufferIteratorItem(_gi.Struct):
    """
    :Constructors:

    ::

        BufferIteratorItem()
    """
    data: int
    roi: Rectangle
class BufferIteratorPriv(_gi.Struct): ...
class BufferMatrix2(_gi.Struct):
    """
    :Constructors:

    ::

        BufferMatrix2()
    """
    coeff: list[float]
    def determinant(self) -> float: ...
    def is_identity(self) -> bool: ...
    def is_scale(self) -> bool: ...
class Color(GObject.Object):
    """
    :Constructors:

    ::

        Color(**properties)
        new(string:str) -> Gegl.Color

    Object GeglColor

    Properties from GeglColor:
      string -> gchararray: String
        A String representation of the GeglColor

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        string: str | None
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> GObject.Object: ...
    @property
    def priv(self) -> ColorPrivate: ...
    def __init__(self, *, string: str | None = ...) -> None: ...
    def duplicate(self) -> Color: ...
    def get_bytes(self, format: Babl.Object) -> GLib.Bytes: ...
    def get_cmyk(self, space: Babl.Object | None = None) -> tuple[float, float, float, float, float]: ...
    def get_components(self, format: Any) -> list[float]: ...
    def get_format(self) -> Babl.Object: ...
    def get_hsla(self, space: Babl.Object | None = None) -> tuple[float, float, float, float]: ...
    def get_hsva(self, space: Babl.Object | None = None) -> tuple[float, float, float, float]: ...
    def get_rgba(self) -> tuple[float, float, float, float]: ...
    def get_rgba_with_space(self, space: Babl.Object) -> tuple[float, float, float, float]: ...
    @classmethod
    def new(cls, string: str) -> Color: ...
    def set_bytes(self, format: Babl.Object, bytes: GLib.Bytes) -> None: ...
    def set_cmyk(self, cyan: float, magenta: float, yellow: float, key: float, alpha: float, space: Babl.Object | None = None) -> None: ...
    def set_components(self, format: Any, components: Sequence[float]) -> None: ...
    def set_hsla(self, hue: float, saturation: float, lightness: float, alpha: float, space: Babl.Object | None = None) -> None: ...
    def set_hsva(self, hue: float, saturation: float, value: float, alpha: float, space: Babl.Object | None = None) -> None: ...
    def set_rgba(self, red: float, green: float, blue: float, alpha: float) -> None: ...
    def set_rgba_with_space(self, red: float, green: float, blue: float, alpha: float, space: Babl.Object) -> None: ...
class ColorClass(_gi.Struct):
    """
    :Constructors:

    ::

        ColorClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class ColorPrivate(_gi.Struct): ...
class Config(GObject.Object):
    """
    :Constructors:

    ::

        Config(**properties)

    Object GeglConfig

    Properties from GeglConfig:
      quality -> gdouble: Quality
        quality/speed trade off 1.0 = full quality, 0.0 = full speed
      tile-cache-size -> guint64: Tile Cache size
        size of tile cache in bytes
      chunk-size -> gint: Chunk size
        the number of pixels processed simultaneously by GEGL.
      swap -> gchararray: Swap
        where gegl stores it's swap files
      swap-compression -> gchararray: Swap compression
        compression algorithm used for data stored in the swap
      tile-width -> gint: Tile width
        default tile width for created buffers.
      tile-height -> gint: Tile height
        default tile height for created buffers.
      threads -> gint: Number of threads
        Number of concurrent evaluation threads
      use-opencl -> gboolean: Use OpenCL
        Try to use OpenCL
      queue-size -> gint: Queue size
        Maximum size of a file backend's writer thread queue (in bytes)
      application-license -> gchararray: Application license
        A list of additional licenses to allow for operations
      mipmap-rendering -> gboolean: mipmap rendering
        Enable code paths for mipmap preview rendering, uses approximations for 50% 25% etc zoom factors to reduce processing.

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        application_license: str | None
        chunk_size: int
        mipmap_rendering: bool
        quality: float
        queue_size: int
        swap: str | None
        swap_compression: str | None
        threads: int
        tile_cache_size: int
        tile_height: int
        tile_width: int
        use_opencl: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, application_license: str | None = ..., chunk_size: int = ..., mipmap_rendering: bool = ..., quality: float = ..., queue_size: int = ..., swap: str | None = ..., swap_compression: str | None = ..., threads: int = ..., tile_cache_size: int = ..., tile_height: int = ..., tile_width: int = ..., use_opencl: bool = ...) -> None: ...
class Curve(GObject.Object):
    """
    :Constructors:

    ::

        Curve(**properties)
        new(y_min:float, y_max:float) -> Gegl.Curve
        new_default() -> Gegl.Curve

    Object GeglCurve

    Signals from GObject:
      notify (GParam)
    """
    @property
    def parent_instance(self) -> GObject.Object: ...
    def add_point(self, x: float, y: float) -> int: ...
    def calc_value(self, x: float) -> float: ...
    def duplicate(self) -> Curve: ...
    def get_point(self, index: int) -> tuple[float, float]: ...
    def get_y_bounds(self) -> tuple[float, float]: ...
    @classmethod
    def new(cls, y_min: float, y_max: float) -> Curve: ...
    @classmethod
    def new_default(cls) -> Curve: ...
    def num_points(self) -> int: ...
    def set_point(self, index: int, x: float, y: float) -> None: ...
class CurveClass(_gi.Struct):
    """
    :Constructors:

    ::

        CurveClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
class Lookup(_gi.Struct):
    """
    :Constructors:

    ::

        Lookup()
    """
    function: Callable[[float, Any | None], float]
    data: int
    shift: int
    positive_min: int
    positive_max: int
    negative_min: int
    negative_max: int
    bitmask: list[int]
    table: list[float]
class Matrix3(GObject.GBoxed):
    """
    :Constructors:

    ::

        Matrix3()
        new() -> Gegl.Matrix3
    """
    coeff: list[float]
    def __init__(self) -> None: ...
    def copy(self) -> Matrix3: ...
    def copy_into(self, src: Matrix3) -> None: ...
    def determinant(self) -> float: ...
    def equal(self, matrix2: Matrix3) -> bool: ...
    def identity(self) -> None: ...
    def invert(self) -> None: ...
    def is_affine(self) -> bool: ...
    def is_identity(self) -> bool: ...
    def is_scale(self) -> bool: ...
    def is_translate(self) -> bool: ...
    def multiply(self, right: Matrix3, product: Matrix3) -> None: ...
    @classmethod
    def new(cls) -> Matrix3: ...
    def originate(self, x: float, y: float) -> None: ...
    def parse_string(self, string: str) -> None: ...
    def round_error(self) -> None: ...
    def to_string(self) -> str: ...
    def transform_point(self, x: float, y: float) -> None: ...
class Metadata(GObject.GInterface, Protocol):
    """
    Interface GeglMetadata

    Signals from GObject:
      notify (GParam)
    """
    def get_resolution(self, unit: _ResolutionUnitValueType, x: float, y: float) -> bool: ...
    def iter_get_value(self, iter: MetadataIter, value: Any) -> bool: ...
    def iter_init(self, iter: MetadataIter) -> None: ...
    def iter_lookup(self, iter: MetadataIter, key: str) -> bool: ...
    def iter_next(self, iter: MetadataIter) -> str: ...
    def iter_set_value(self, iter: MetadataIter, value: Any) -> bool: ...
    def register_map(self, file_module: str, flags: int, map: Sequence[MetadataMap]) -> None: ...
    def set_resolution(self, unit: _ResolutionUnitValueType, x: float, y: float) -> bool: ...
    def unregister_map(self) -> None: ...
class MetadataHash(MetadataStore):
    """
    :Constructors:

    ::

        MetadataHash(**properties)
        new() -> Gegl.MetadataStore

    Object GeglMetadataHash

    Signals from GeglMetadataStore:
      changed (GParam)
      mapped (gchararray, gboolean)
      unmapped (gchararray, gchararray)
      generate-value (GParam, GValue) -> gboolean
      parse-value (GParam, GValue) -> gboolean

    Properties from GeglMetadataStore:
      resolution-unit -> GeglResolutionUnit: Resolution Unit
        Units for image resolution
      resolution-x -> gdouble: Resolution X
        X Resolution
      resolution-y -> gdouble: Resolution Y
        X Resolution
      file-module-name -> gchararray: File Module Name
        Name of currently active file module or NULL
      title -> gchararray: Title
        Short title or caption
      artist -> gchararray: Artist
        Name of image creator
      description -> gchararray: Description
        Description of image (possibly long)
      copyright -> gchararray: Copyright
        Copyright notice
      disclaimer -> gchararray: Disclaimer
        Legal disclaimer
      warning -> gchararray: Warning
        Warning of nature of content
      comment -> gchararray: Comment
        Miscellaneous comment
      software -> gchararray: Software
        Software used to create the image
      source -> gchararray: Source
        Device used to create the image
      timestamp -> GDateTime: Timestamp
        Image creation time

    Signals from GObject:
      notify (GParam)
    """
    def __init__(self, *, artist: str = ..., comment: str = ..., copyright: str = ..., description: str = ..., disclaimer: str = ..., resolution_unit: _ResolutionUnitValueType = ..., resolution_x: float = ..., resolution_y: float = ..., software: str = ..., source: str = ..., timestamp: GLib.DateTime = ..., title: str = ..., warning: str = ...) -> None: ...
    @classmethod
    def new(cls) -> MetadataHash: ...
class MetadataHashClass(_gi.Struct):
    """
    :Constructors:

    ::

        MetadataHashClass()
    """
    @property
    def parent_class(self) -> MetadataStoreClass: ...
class MetadataInterface(_gi.Struct):
    """
    :Constructors:

    ::

        MetadataInterface()
    """
    @property
    def base_iface(self) -> GObject.TypeInterface: ...
    @property
    def register_map(self) -> Callable[[Metadata, str, int, Sequence[MetadataMap], int], None]: ...
    @property
    def set_resolution(self) -> Callable[[Metadata, _ResolutionUnitValueType, float, float], bool]: ...
    @property
    def get_resolution(self) -> Callable[[Metadata, _ResolutionUnitValueType, float, float], bool]: ...
    @property
    def iter_lookup(self) -> Callable[[Metadata, MetadataIter, str], bool]: ...
    @property
    def iter_init(self) -> Callable[[Metadata, MetadataIter], None]: ...
    @property
    def iter_next(self) -> Callable[[Metadata, MetadataIter], str]: ...
    @property
    def iter_set_value(self) -> Callable[[Metadata, MetadataIter, Any], bool]: ...
    @property
    def iter_get_value(self) -> Callable[[Metadata, MetadataIter, Any], bool]: ...
class MetadataIter(_gi.Struct):
    """
    :Constructors:

    ::

        MetadataIter()
    """
    @property
    def stamp(self) -> int: ...
    @property
    def user_data(self) -> int: ...
    @property
    def user_data2(self) -> int: ...
    @property
    def user_data3(self) -> int: ...
class MetadataMap(_gi.Struct):
    """
    :Constructors:

    ::

        MetadataMap()
    """
    local_name: str
    name: str
    transform: Callable[[Any, Any], None]
class MetadataStore(GObject.Object, Metadata):
    """
    :Constructors:

    ::

        MetadataStore(**properties)

    Object GeglMetadataStore

    Signals from GeglMetadataStore:
      changed (GParam)
      mapped (gchararray, gboolean)
      unmapped (gchararray, gchararray)
      generate-value (GParam, GValue) -> gboolean
      parse-value (GParam, GValue) -> gboolean

    Properties from GeglMetadataStore:
      resolution-unit -> GeglResolutionUnit: Resolution Unit
        Units for image resolution
      resolution-x -> gdouble: Resolution X
        X Resolution
      resolution-y -> gdouble: Resolution Y
        X Resolution
      file-module-name -> gchararray: File Module Name
        Name of currently active file module or NULL
      title -> gchararray: Title
        Short title or caption
      artist -> gchararray: Artist
        Name of image creator
      description -> gchararray: Description
        Description of image (possibly long)
      copyright -> gchararray: Copyright
        Copyright notice
      disclaimer -> gchararray: Disclaimer
        Legal disclaimer
      warning -> gchararray: Warning
        Warning of nature of content
      comment -> gchararray: Comment
        Miscellaneous comment
      software -> gchararray: Software
        Software used to create the image
      source -> gchararray: Source
        Device used to create the image
      timestamp -> GDateTime: Timestamp
        Image creation time

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        artist: str
        comment: str
        copyright: str
        description: str
        disclaimer: str
        @property
        def file_module_name(self) -> str: ...
        @property
        def resolution_unit(self) -> ResolutionUnit: ...
        @resolution_unit.setter
        def resolution_unit(self, value: _ResolutionUnitValueType) -> None: ...
        resolution_x: float
        resolution_y: float
        software: str
        source: str
        timestamp: GLib.DateTime
        title: str
        warning: str
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> GObject.Object: ...
    def __init__(self, *, artist: str = ..., comment: str = ..., copyright: str = ..., description: str = ..., disclaimer: str = ..., resolution_unit: _ResolutionUnitValueType = ..., resolution_x: float = ..., resolution_y: float = ..., software: str = ..., source: str = ..., timestamp: GLib.DateTime = ..., title: str = ..., warning: str = ...) -> None: ...
    def declare(self, pspec: GObject.ParamSpec) -> None: ...
    def do__declare(self, pspec: GObject.ParamSpec, shadow: bool, /) -> None: ...
    def do__get_value(self, name: str, /) -> Any: ...
    def do_has_value(self, name: str, /) -> bool: ...
    def do_register_hook(self, file_module_name: str, flags: int, /) -> None: ...
    def do_set_value(self, name: str, value: Any, /) -> None: ...
    def get_artist(self) -> str: ...
    def get_comment(self) -> str: ...
    def get_copyright(self) -> str: ...
    def get_description(self) -> str: ...
    def get_disclaimer(self) -> str: ...
    def get_file_module_name(self) -> str: ...
    def get_resolution_unit(self) -> ResolutionUnit: ...
    def get_resolution_x(self) -> float: ...
    def get_resolution_y(self) -> float: ...
    def get_software(self) -> str: ...
    def get_source(self) -> str: ...
    def get_string(self, name: str) -> str: ...
    def get_timestamp(self) -> GLib.DateTime: ...
    def get_title(self) -> str: ...
    def get_value(self, name: str, value: Any) -> Any: ...
    def get_warning(self) -> str: ...
    def has_value(self, name: str) -> bool: ...
    def notify(self, pspec: GObject.ParamSpec, shadow: bool) -> None: ...
    def register(self, local_name: str, name: str, transform: Callable[[Any, Any], None]) -> None: ...
    def set_artist(self, artist: str) -> None: ...
    def set_comment(self, comment: str) -> None: ...
    def set_copyright(self, copyright: str) -> None: ...
    def set_description(self, description: str) -> None: ...
    def set_disclaimer(self, disclaimer: str) -> None: ...
    def set_resolution_unit(self, unit: _ResolutionUnitValueType) -> None: ...
    def set_resolution_x(self, resolution_x: float) -> None: ...
    def set_resolution_y(self, resolution_y: float) -> None: ...
    def set_software(self, software: str) -> None: ...
    def set_source(self, source: str) -> None: ...
    def set_string(self, name: str, string: str) -> None: ...
    def set_timestamp(self, timestamp: GLib.DateTime) -> None: ...
    def set_title(self, title: str) -> None: ...
    def set_value(self, name: str, value: Any) -> None: ...
    def set_warning(self, warning: str) -> None: ...
    def typeof_value(self, name: str) -> type[Any]: ...
class MetadataStoreClass(_gi.Struct):
    """
    :Constructors:

    ::

        MetadataStoreClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
    @property
    def pspec(self) -> int: ...
    @property
    def set_value(self) -> Callable[[MetadataStore, str, Any], None]: ...
    @property
    def has_value(self) -> Callable[[MetadataStore, str], bool]: ...
    @property
    def register_hook(self) -> Callable[[MetadataStore, str, int], None]: ...
    @property
    def parse_value(self) -> int: ...
    @property
    def generate_value(self) -> int: ...
    @property
    def padding(self) -> list[int]: ...
class Node(GObject.Object):
    """
    :Constructors:

    ::

        Node(**properties)
        new() -> Gegl.Node
        new_from_file(path:str) -> Gegl.Node
        new_from_serialized(chaindata:str, path_root:str) -> Gegl.Node
        new_from_xml(xmldata:str, path_root:str) -> Gegl.Node

    Object GeglNode

    Signals from GeglNode:
      invalidated (GeglRectangle)
      computed (GeglRectangle)
      progress (gdouble)

    Properties from GeglNode:
      operation -> gchararray: Operation Type
        The type of associated GeglOperation
      gegl-operation -> GeglOperation: Operation Object
        The associated GeglOperation instance
      name -> gchararray: Name
        The name of the node
      dont-cache -> gboolean: Do not cache
        Do not cache the result of this operation, the property is inherited by children created from a node. (Deprecated for "cache-policy".)
      cache-policy -> GeglCachePolicy: Cache Policy
        Cache policy for this node, the property is inherited by children created from a node.
      use-opencl -> gboolean: Use OpenCL
        Use the OpenCL version of this operation if available, this property is inherited by children created from a node.
      passthrough -> gboolean: Passthrough
        Act as a nop, passing input unmodifed through to ouput.

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        @property
        def cache_policy(self) -> CachePolicy: ...
        @cache_policy.setter
        def cache_policy(self, value: _CachePolicyValueType) -> None: ...
        dont_cache: bool
        gegl_operation: Operation | None
        name: str | None
        @property
        def operation(self) -> str: ...
        @operation.setter
        def operation(self, value: str | None) -> None: ...
        passthrough: bool
        use_opencl: bool
    @property
    def props(self) -> Props: ...
    def __init__(self, *, cache_policy: _CachePolicyValueType = ..., dont_cache: bool = ..., gegl_operation: Operation | None = ..., name: str | None = ..., operation: str | None = ..., passthrough: bool = ..., use_opencl: bool = ...) -> None: ...
    def add_child(self, child: Node) -> Node: ...
    def blit_buffer(self, buffer: Buffer | None, roi: Rectangle | None, level: int, abyss_policy: _AbyssPolicyValueType) -> None: ...
    def connect(self, a_pad_name: str, b: Node, b_pad_name: str) -> bool: ...
    def connect_from(self, input_pad_name: str, source: Node, output_pad_name: str) -> bool: ...
    def connect_to(self, output_pad_name: str, sink: Node, input_pad_name: str) -> bool: ...
    def create_child(self, operation: str) -> Node: ...
    def detect(self, x: int, y: int) -> Node: ...
    def disconnect(self, input_pad: str) -> bool: ...
    def find_property(self, property_name: str) -> GObject.ParamSpec: ...
    def get_bounding_box(self) -> Rectangle: ...
    def get_children(self) -> list[Node]: ...
    def get_consumers(self, output_pad: str) -> tuple[int, list[Node], list[str]]: ...
    def get_gegl_operation(self) -> Operation | None: ...
    def get_input_proxy(self, pad_name: str) -> Node: ...
    def get_operation(self) -> str: ...
    def get_output_proxy(self, pad_name: str) -> Node: ...
    def get_pad_description(self, pad_name: str) -> str: ...
    def get_pad_label(self, pad_name: str) -> str: ...
    def get_parent(self) -> Node: ...
    def get_passthrough(self) -> bool: ...
    def get_producer(self, input_pad_name: str, output_pad_name: str | None = None) -> Node: ...
    def get_property(self, property_name: str) -> Any: ...
    def has_pad(self, pad_name: str) -> bool: ...
    def is_graph(self) -> bool: ...
    def link(self, sink: Node) -> None: ...
    def list_input_pads(self) -> list[str]: ...
    def list_output_pads(self) -> list[str]: ...
    @classmethod
    def new(cls) -> Node: ...
    @classmethod
    def new_from_file(cls, path: str) -> Node: ...
    @classmethod
    def new_from_serialized(cls, chaindata: str, path_root: str) -> Node: ...
    @classmethod
    def new_from_xml(cls, xmldata: str, path_root: str) -> Node: ...
    def new_processor(self, rectangle: Rectangle) -> Processor: ...
    def process(self) -> None: ...
    def progress(self, progress: float, message: str) -> None: ...
    def remove_child(self, child: Node) -> Node: ...
    def set_enum_as_string(self, key: str, value: str) -> None: ...
    def set_passthrough(self, passthrough: bool) -> None: ...
    def set_property(self, property_name: str, value: Any) -> None: ...
    def set_time(self, time: float) -> None: ...
    def to_xml(self, path_root: str) -> str: ...
    def to_xml_full(self, tail: Node | None, path_root: str) -> str: ...
class Operation(GObject.Object):
    """
    :Constructors:

    ::

        Operation(**properties)

    Object GeglOperation

    Signals from GObject:
      notify (GParam)
    """
    @staticmethod
    def find_property(operation_type: str, property_name: str) -> GObject.ParamSpec: ...
    @staticmethod
    def get_key(operation_type: str, key_name: str) -> str: ...
    @staticmethod
    def get_op_version(op_name: str) -> str: ...
    @staticmethod
    def get_property_key(operation_type: str, property_name: str, property_key_name: str) -> str: ...
    @staticmethod
    def list_keys(operation_type: str) -> list[str]: ...
    @staticmethod
    def list_properties(operation_type: str) -> list[GObject.ParamSpec]: ...
    @staticmethod
    def list_property_keys(operation_type: str, property_name: str) -> list[str]: ...
class OperationContext(_gi.Struct): ...
class ParamAudioFragment(GObject.ParamSpec):
    """
    :Constructors:

    ::

        ParamAudioFragment(**properties)
    """
class ParamColor(GObject.ParamSpec):
    """
    :Constructors:

    ::

        ParamColor(**properties)
    """
class ParamCurve(GObject.ParamSpec):
    """
    :Constructors:

    ::

        ParamCurve(**properties)
    """
class ParamDouble(GObject.ParamSpecDouble):
    """
    :Constructors:

    ::

        ParamDouble(**properties)
    """
class ParamEnum(GObject.ParamSpecEnum):
    """
    :Constructors:

    ::

        ParamEnum(**properties)
    """
class ParamFilePath(GObject.ParamSpecString):
    """
    :Constructors:

    ::

        ParamFilePath(**properties)
    """
class ParamFormat(GObject.ParamSpecPointer):
    """
    :Constructors:

    ::

        ParamFormat(**properties)
    """
class ParamInt(GObject.ParamSpecInt):
    """
    :Constructors:

    ::

        ParamInt(**properties)
    """
class ParamPath(GObject.ParamSpec):
    """
    :Constructors:

    ::

        ParamPath(**properties)
    """
class ParamSeed(GObject.ParamSpecUInt):
    """
    :Constructors:

    ::

        ParamSeed(**properties)
    """
class ParamSpecDouble(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecDouble()
    """
    parent_instance: GObject.ParamSpecDouble
    ui_minimum: float
    ui_maximum: float
    ui_gamma: float
    ui_step_small: float
    ui_step_big: float
    ui_digits: int
    def set_digits(self, digits: int) -> None: ...
    def set_steps(self, small_step: float, big_step: float) -> None: ...
class ParamSpecEnum(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecEnum()
    """
    parent_instance: GObject.ParamSpecEnum
    excluded_values: list[int]
    def exclude_value(self, value: int) -> None: ...
class ParamSpecFilePath(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecFilePath()
    """
    parent_instance: GObject.ParamSpecString
    no_validate: int
    null_ok: int
class ParamSpecFormat(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecFormat()
    """
    parent_instance: GObject.ParamSpecPointer
class ParamSpecInt(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecInt()
    """
    parent_instance: GObject.ParamSpecInt
    ui_minimum: int
    ui_maximum: int
    ui_gamma: float
    ui_step_small: int
    ui_step_big: int
    def set_steps(self, small_step: int, big_step: int) -> None: ...
class ParamSpecSeed(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecSeed()
    """
    parent_instance: GObject.ParamSpecUInt
    ui_minimum: int
    ui_maximum: int
class ParamSpecString(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecString()
    """
    parent_instance: GObject.ParamSpecString
    no_validate: int
    null_ok: int
class ParamSpecUri(_gi.Struct):
    """
    :Constructors:

    ::

        ParamSpecUri()
    """
    parent_instance: GObject.ParamSpecString
    no_validate: int
    null_ok: int
class ParamString(GObject.ParamSpecString):
    """
    :Constructors:

    ::

        ParamString(**properties)
    """
class ParamUri(GObject.ParamSpecString):
    """
    :Constructors:

    ::

        ParamUri(**properties)
    """
class Path(GObject.Object):
    """
    :Constructors:

    ::

        Path(**properties)
        new() -> Gegl.Path
        new_from_string(instructions:str) -> Gegl.Path

    Object GeglPath

    Signals from GeglPath:
      changed (gpointer)

    Signals from GObject:
      notify (GParam)
    """
    @property
    def parent_instance(self) -> GObject.Object: ...
    @staticmethod
    def add_type(type: int, items: int, description: str) -> None: ...
    def calc(self, pos: float) -> tuple[bool, float, float]: ...
    def calc_y_for_x(self, x: float) -> tuple[int, float]: ...
    def clear(self) -> None: ...
    def closest_point(self, x: float, y: float) -> tuple[float, float, float, int]: ...
    def dirty(self) -> None: ...
    def foreach(self, each_item: Callable[[PathItem, Unpack[_DataTs]], None], *user_data: Unpack[_DataTs]) -> None: ...
    def foreach_flat(self, each_item: Callable[[PathItem, Unpack[_DataTs]], None], *user_data: Unpack[_DataTs]) -> None: ...
    def freeze(self) -> None: ...
    def get_bounds(self) -> tuple[float, float, float, float]: ...
    def get_length(self) -> float: ...
    def get_matrix(self) -> Matrix3: ...
    def get_n_nodes(self) -> int: ...
    def get_node(self, index: int) -> tuple[bool, PathItem]: ...
    def insert_node(self, pos: int, node: PathItem) -> None: ...
    def is_empty(self) -> bool: ...
    @classmethod
    def new(cls) -> Path: ...
    @classmethod
    def new_from_string(cls, instructions: str) -> Path: ...
    def parse_string(self, instructions: str) -> None: ...
    def remove_node(self, pos: int) -> None: ...
    def replace_node(self, pos: int, node: PathItem) -> None: ...
    def set_matrix(self, matrix: Matrix3) -> None: ...
    def thaw(self) -> None: ...
    def to_string(self) -> str: ...
class PathClass(_gi.Struct): ...
class PathItem(_gi.Struct):
    """
    :Constructors:

    ::

        PathItem()
    """
    type: int
    point: list[PathPoint]
class PathList(_gi.Struct):
    """
    :Constructors:

    ::

        PathList()
    """
    next: int
    d: PathItem
class PathPoint(_gi.Struct):
    """
    :Constructors:

    ::

        PathPoint()
    """
    x: float
    y: float
class Processor(GObject.Object):
    """
    :Constructors:

    ::

        Processor(**properties)

    Object GeglProcessor

    Properties from GeglProcessor:
      node -> GeglNode: GeglNode
        The GeglNode to process (will saturate the provider's cache if the provided node is a sink node)
      chunksize -> gint: chunksize
        Size of chunks being rendered (larger chunks need more memory to do the processing).
      progress -> gdouble: progress
        query progress; 0.0 is not started, 1.0 is done.
      rectangle -> gpointer: rectangle
        The rectangle of the region to process.

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        @property
        def chunksize(self) -> int: ...
        @property
        def node(self) -> Never: ...
        @node.setter
        def node(self, value: Node | None) -> None: ...
        progress: float
        @property
        def rectangle(self) -> int: ...
        @rectangle.setter
        def rectangle(self, value: int | Any | None) -> None: ...
    @property
    def props(self) -> Props: ...
    def __init__(self, *, chunksize: int = ..., node: Node | None = ..., progress: float = ..., rectangle: int | Any | None = ...) -> None: ...
    def get_buffer(self) -> Buffer: ...
    def set_level(self, level: int) -> None: ...
    def set_rectangle(self, rectangle: Rectangle) -> None: ...
    def set_scale(self, scale: float) -> None: ...
    def work(self) -> tuple[bool, float]: ...
class Random(GObject.GBoxed):
    """
    :Constructors:

    ::

        new() -> Gegl.Random
        new_with_seed(seed:int) -> Gegl.Random
    """
    def __init__(self) -> None: ...
    def duplicate(self) -> Random: ...
    def float(self, x: int, y: int, z: int, n: int) -> float: ...
    def float_range(self, x: int, y: int, z: int, n: int, min: float, max: float) -> float: ...
    def free(self) -> None: ...
    def int(self, x: int, y: int, z: int, n: int) -> int: ...
    def int_range(self, x: int, y: int, z: int, n: int, min: int, max: int) -> int: ...
    @classmethod
    def new(cls) -> Random: ...
    @classmethod
    def new_with_seed(cls, seed: int) -> Random: ...
    def set_seed(self, seed: int) -> None: ...
class Rectangle(GObject.GBoxed):
    """
    :Constructors:

    ::

        Rectangle()
        new(x:int, y:int, width:int, height:int) -> Gegl.Rectangle
    """
    x: int
    y: int
    width: int
    height: int
    def align(self, rectangle: Rectangle, tile: Rectangle, alignment: _RectangleAlignmentValueType) -> bool: ...
    def align_to_buffer(self, rectangle: Rectangle, buffer: Buffer, alignment: _RectangleAlignmentValueType) -> bool: ...
    def bounding_box(self, source1: Rectangle, source2: Rectangle) -> None: ...
    def contains(self, child: Rectangle) -> bool: ...
    def copy(self, source: Rectangle) -> None: ...
    def dump(self) -> None: ...
    def dup(self) -> Rectangle: ...
    def equal(self, rectangle2: Rectangle) -> bool: ...
    def equal_coords(self, x: int, y: int, width: int, height: int) -> bool: ...
    @staticmethod
    def infinite_plane() -> Rectangle: ...
    def intersect(self, src1: Rectangle, src2: Rectangle) -> bool: ...
    def is_empty(self) -> bool: ...
    def is_infinite_plane(self) -> bool: ...
    @classmethod
    def new(cls, x: int, y: int, width: int, height: int) -> Rectangle: ...
    def set(self, x: int, y: int, width: int, height: int) -> None: ...
    def subtract(self, minuend: Rectangle, subtrahend: Rectangle) -> int: ...
    def subtract_bounding_box(self, minuend: Rectangle, subtrahend: Rectangle) -> bool: ...
    def xor(self, source1: Rectangle, source2: Rectangle) -> int: ...
class Sampler(_gi.Struct):
    def get(self, x: float, y: float, scale: BufferMatrix2, output: int | Any | None, repeat_mode: _AbyssPolicyValueType) -> None: ...
    def get_context_rect(self) -> Rectangle: ...
class Stats(GObject.Object):
    """
    :Constructors:

    ::

        Stats(**properties)

    Object GeglStats

    Properties from GeglStats:
      tile-cache-total -> guint64: Tile Cache total size
        Total size of tile cache in bytes
      tile-cache-total-max -> guint64: Tile Cache maximal total size
        Maximal total size of tile cache throughout the session in bytes
      tile-cache-total-uncompressed -> guint64: Tile Cache total uncompressed size
        Total size of tile cache if no compression was employed in bytes
      tile-cache-hits -> gint: Tile Cache hits
        Number of tile cache hits
      tile-cache-misses -> gint: Tile Cache misses
        Number of tile cache misses
      swap-total -> guint64: Swap total size
        Total size of the data in the swap
      swap-total-uncompressed -> guint64: Swap total uncompressed size
        Total size of if the data in the swap if no compression was employed in bytes
      swap-file-size -> guint64: Swap file size
        Size of the swap file
      swap-busy -> gboolean: Swap busy
        Whether there is work queued for the swap
      swap-queued-total -> guint64: Swap total queued size
        Total size of the data queued for writing to the swap
      swap-queue-full -> gboolean: Swap queue full
        Whether the swap queue is full
      swap-queue-stalls -> gint: Swap queue stall count
        Number of times writing to the swap has been stalled, due to a full queue
      swap-reading -> gboolean: Swap reading
        Whether data is being read from the swap
      swap-read-total -> guint64: Swap read total
        Total amount of data read from the swap
      swap-writing -> gboolean: Swap writing
        Whether data is being written to the swap
      swap-write-total -> guint64: Swap write total
        Total amount of data written to the swap
      zoom-total -> guint64: Zoom total
        Total size of data processed by the zoom tile handler
      tile-alloc-total -> guint64: Tile allocator total
        Total size of tile-allocator memory
      scratch-total -> guint64: Scratch total
        Total size of scratch memory
      assigned-threads -> gint: Assigned threads
        Number of assigned worker threads
      active-threads -> gint: Active threads
        Number of active worker threads

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(GObject.Object.Props):
        @property
        def active_threads(self) -> int: ...
        @property
        def assigned_threads(self) -> int: ...
        @property
        def scratch_total(self) -> int: ...
        @property
        def swap_busy(self) -> bool: ...
        @property
        def swap_file_size(self) -> int: ...
        @property
        def swap_queue_full(self) -> bool: ...
        @property
        def swap_queue_stalls(self) -> int: ...
        @property
        def swap_queued_total(self) -> int: ...
        @property
        def swap_read_total(self) -> int: ...
        @property
        def swap_reading(self) -> bool: ...
        @property
        def swap_total(self) -> int: ...
        @property
        def swap_total_uncompressed(self) -> int: ...
        @property
        def swap_write_total(self) -> int: ...
        @property
        def swap_writing(self) -> bool: ...
        @property
        def tile_alloc_total(self) -> int: ...
        @property
        def tile_cache_hits(self) -> int: ...
        @property
        def tile_cache_misses(self) -> int: ...
        @property
        def tile_cache_total(self) -> int: ...
        @property
        def tile_cache_total_max(self) -> int: ...
        @property
        def tile_cache_total_uncompressed(self) -> int: ...
        @property
        def zoom_total(self) -> int: ...
    @property
    def props(self) -> Props: ...
class Tile(_gi.Struct): ...
class TileBackend(TileSource):
    """
    :Constructors:

    ::

        TileBackend(**properties)

    Object GeglTileBackend

    Properties from GeglTileBackend:
      tile-width -> gint: tile-width
        Tile width in pixels
      tile-height -> gint: tile-height
        Tile height in pixels
      px-size -> gint: px-size
        Size of a single pixel in bytes
      tile-size -> gint: tile-size
        Size of the tiles linear buffer in bytes
      format -> gpointer: format
        babl format
      flush-on-destroy -> gboolean: flush-on-destroy
        Cache tiles will be flushed before the backend is destroyed

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(TileSource.Props):
        flush_on_destroy: bool
        @property
        def format(self) -> int: ...
        @property
        def px_size(self) -> int: ...
        @property
        def tile_height(self) -> int: ...
        @property
        def tile_size(self) -> int: ...
        @property
        def tile_width(self) -> int: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> TileSource: ...
    @property
    def priv(self) -> TileBackendPrivate: ...
    def __init__(self, *, flush_on_destroy: bool = ..., format: int | Any | None = ..., tile_height: int = ..., tile_width: int = ...) -> None: ...
    def command(self, command: TileCommand, x: int, y: int, z: int, data: int | Any | None = None) -> int: ...
    def get_flush_on_destroy(self) -> bool: ...
    def get_tile_height(self) -> int: ...
    def get_tile_size(self) -> int: ...
    def get_tile_width(self) -> int: ...
    def peek_storage(self) -> TileSource: ...
    def set_extent(self, rectangle: Rectangle) -> None: ...
    def set_flush_on_destroy(self, flush_on_destroy: bool) -> None: ...
    @staticmethod
    def unlink_swap(path: str) -> None: ...
class TileBackendClass(_gi.Struct):
    """
    :Constructors:

    ::

        TileBackendClass()
    """
    @property
    def parent_class(self) -> TileSourceClass: ...
    @property
    def padding(self) -> list[int]: ...
class TileBackendPrivate(_gi.Struct): ...
class TileCopyParams(_gi.Struct):
    """
    :Constructors:

    ::

        TileCopyParams()
    """
    dst_buffer: Buffer
    dst_x: int
    dst_y: int
    dst_z: int
class TileHandler(TileSource):
    """
    :Constructors:

    ::

        TileHandler(**properties)

    Object GeglTileHandler

    Properties from GeglTileHandler:
      source -> GObject: GeglBuffer
        The tilestore to be a facade for

    Signals from GObject:
      notify (GParam)
    """
    @type_check_only
    class Props(TileSource.Props):
        @property
        def source(self) -> GObject.Object | None: ...
        @source.setter
        def source(self, value: GObject.Object) -> None: ...
    @property
    def props(self) -> Props: ...
    @property
    def parent_instance(self) -> TileSource: ...
    @property
    def source(self) -> TileSource: ...
    @property
    def priv(self) -> TileHandlerPrivate: ...
    def __init__(self, *, source: GObject.Object = ...) -> None: ...
    def damage_rect(self, rect: Rectangle) -> None: ...
    def damage_tile(self, x: int, y: int, z: int, damage: int) -> None: ...
    def lock(self) -> None: ...
    def set_source(self, source: TileSource) -> None: ...
    def unlock(self) -> None: ...
class TileHandlerClass(_gi.Struct):
    """
    :Constructors:

    ::

        TileHandlerClass()
    """
    @property
    def parent_class(self) -> TileSourceClass: ...
class TileHandlerPrivate(_gi.Struct): ...
class TileSource(GObject.Object):
    """
    :Constructors:

    ::

        TileSource(**properties)

    Object GeglTileSource

    Signals from GObject:
      notify (GParam)
    """
    @property
    def parent_instance(self) -> GObject.Object: ...
    @property
    def command(self) -> Callable[[TileSource, TileCommand, int, int, int, Any | None], int]: ...
    @property
    def padding(self) -> list[int]: ...
class TileSourceClass(_gi.Struct):
    """
    :Constructors:

    ::

        TileSourceClass()
    """
    @property
    def parent_class(self) -> GObject.ObjectClass: ...
    @property
    def padding(self) -> list[int]: ...

class AccessMode(GObject.GFlags):
    READ = 1
    READWRITE = 3
    WRITE = 2
_AccessModeLiteralType: TypeAlias = Literal['Read', 'Read/Write', 'Write', 'read', 'readwrite', 'write']
_AccessModeValueType: TypeAlias = AccessMode | _AccessModeLiteralType | tuple[_AccessModeLiteralType, ...]
class BlitFlags(IntFlag):
    CACHE = 1
    DEFAULT = 0
    DIRTY = 2
class PadType(IntFlag):
    INPUT = 512
    OUTPUT = 256
class SerializeFlag(IntFlag):
    BAKE_ANIM = 8
    INDENT = 4
    TRIM_DEFAULTS = 1
    VERSION = 2

class AbyssPolicy(GObject.GEnum):
    BLACK = 3
    CLAMP = 1
    LOOP = 2
    NONE = 0
    WHITE = 4
_AbyssPolicyLiteralType: TypeAlias = Literal['Black', 'Clamp', 'Loop', 'None', 'White', 'black', 'clamp', 'loop', 'none', 'white']
_AbyssPolicyValueType: TypeAlias = AbyssPolicy | _AbyssPolicyLiteralType
class BablVariant(GObject.GEnum):
    ADD_ALPHA = 8
    FLOAT = 0
    LINEAR = 1
    LINEAR_PREMULTIPLIED = 4
    LINEAR_PREMULTIPLIED_IF_ALPHA = 6
    NON_LINEAR = 2
    PERCEPTUAL = 3
    PERCEPTUAL_PREMULTIPLIED = 5
    PERCEPTUAL_PREMULTIPLIED_IF_ALPHA = 7
_BablVariantLiteralType: TypeAlias = Literal['Float', 'Linear', 'Linear-premultiplied', 'Linear-premultiplied-if-alpha', 'Non-linear', 'Perceptual', 'Perceptual-premultiplied', 'Perceptual-premultiplied-if-alpha', 'add-alpha', 'float', 'linear', 'linear-premultiplied', 'linear-premultiplied-if-alpha', 'non-linear', 'perceptual', 'perceptual-premultiplied', 'perceptual-premultiplied-if-alpha']
_BablVariantValueType: TypeAlias = BablVariant | _BablVariantLiteralType
class CachePolicy(GObject.GEnum):
    ALWAYS = 2
    AUTO = 0
    NEVER = 1
_CachePolicyLiteralType: TypeAlias = Literal['Always', 'Auto', 'Never', 'always', 'auto', 'never']
_CachePolicyValueType: TypeAlias = CachePolicy | _CachePolicyLiteralType
class DistanceMetric(GObject.GEnum):
    CHEBYSHEV = 2
    EUCLIDEAN = 0
    MANHATTAN = 1
_DistanceMetricLiteralType: TypeAlias = Literal['Chebyshev', 'Euclidean', 'Manhattan', 'chebyshev', 'euclidean', 'manhattan']
_DistanceMetricValueType: TypeAlias = DistanceMetric | _DistanceMetricLiteralType
class DitherMethod(GObject.GEnum):
    ADD = 5
    ADD_COVARIANT = 6
    BAYER = 2
    BLUE_NOISE = 9
    BLUE_NOISE_COVARIANT = 10
    FLOYD_STEINBERG = 1
    NONE = 0
    RANDOM = 3
    RANDOM_COVARIANT = 4
    XOR = 7
    XOR_COVARIANT = 8
_DitherMethodLiteralType: TypeAlias = Literal['Arithmetic add', 'Arithmetic add covariant', 'Arithmetic xor', 'Arithmetic xor covariant', 'Bayer', 'Blue Noise', 'Blue Noise Covariant', 'Floyd-Steinberg', 'None', 'Random', 'Random Covariant', 'add', 'add-covariant', 'bayer', 'blue-noise', 'blue-noise-covariant', 'floyd-steinberg', 'none', 'random', 'random-covariant', 'xor', 'xor-covariant']
_DitherMethodValueType: TypeAlias = DitherMethod | _DitherMethodLiteralType
class MapFlags(IntEnum):
    MAP_EXCLUDE_UNMAPPED = 1
class Orientation(GObject.GEnum):
    HORIZONTAL = 0
    VERTICAL = 1
_OrientationLiteralType: TypeAlias = Literal['Horizontal', 'Vertical', 'horizontal', 'vertical']
_OrientationValueType: TypeAlias = Orientation | _OrientationLiteralType
class RectangleAlignment(GObject.GEnum):
    NEAREST = 2
    SUBSET = 0
    SUPERSET = 1
_RectangleAlignmentLiteralType: TypeAlias = Literal['Nearest', 'Subset', 'Superset', 'nearest', 'subset', 'superset']
_RectangleAlignmentValueType: TypeAlias = RectangleAlignment | _RectangleAlignmentLiteralType
class ResolutionUnit(GObject.GEnum):
    DPI = 1
    DPM = 2
    NONE = 0
_ResolutionUnitLiteralType: TypeAlias = Literal['GEGL_RESOLUTION_UNIT_DPI', 'GEGL_RESOLUTION_UNIT_DPM', 'GEGL_RESOLUTION_UNIT_NONE', 'dpi', 'dpm', 'none']
_ResolutionUnitValueType: TypeAlias = ResolutionUnit | _ResolutionUnitLiteralType
class SamplerType(GObject.GEnum):
    CUBIC = 2
    LINEAR = 1
    LOHALO = 4
    NEAREST = 0
    NOHALO = 3
_SamplerTypeLiteralType: TypeAlias = Literal['Cubic', 'Linear', 'LoHalo', 'Nearest', 'NoHalo', 'cubic', 'linear', 'lohalo', 'nearest', 'nohalo']
_SamplerTypeValueType: TypeAlias = SamplerType | _SamplerTypeLiteralType
class SplitStrategy(IntEnum):
    AUTO = 0
    HORIZONTAL = 1
    VERTICAL = 2
class TileCommand(IntEnum):
    EGL_TILE_COPY = 9
    EGL_TILE_EXIST = 4
    EGL_TILE_FLUSH = 6
    EGL_TILE_GET = 2
    EGL_TILE_IDLE = 0
    EGL_TILE_IS_CACHED = 3
    EGL_TILE_LAST_COMMAND = 10
    EGL_TILE_REFETCH = 7
    EGL_TILE_REINIT = 8
    EGL_TILE_SET = 1
    EGL_TILE_VOID = 5
    GEGL_TILE_LAST_0_4_8_COMMAND = 9

