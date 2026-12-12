"""Minimal protobuf wire-format decoder (no schema, no dependencies)."""

import struct
import sys
from array import array

_LITTLE = sys.byteorder == "little"


def iter_fields(buf):
    """Yield (field_number, wire_type, value) for one message.

    value is an int for varints, bytes for length-delimited fields, a float
    for fixed64 (every fixed64 field in spark's schema is a double) and raw
    bytes for fixed32.
    """
    i = 0
    n = len(buf)
    while i < n:
        key = 0
        shift = 0
        while True:
            c = buf[i]
            i += 1
            key |= (c & 0x7F) << shift
            if c < 0x80:
                break
            shift += 7
        field = key >> 3
        wt = key & 7
        if wt == 0:
            v = 0
            shift = 0
            while True:
                c = buf[i]
                i += 1
                v |= (c & 0x7F) << shift
                if c < 0x80:
                    break
                shift += 7
            yield field, 0, v
        elif wt == 2:
            ln = 0
            shift = 0
            while True:
                c = buf[i]
                i += 1
                ln |= (c & 0x7F) << shift
                if c < 0x80:
                    break
                shift += 7
            yield field, 2, buf[i:i + ln]
            i += ln
        elif wt == 1:
            yield field, 1, struct.unpack_from("<d", buf, i)[0]
            i += 8
        elif wt == 5:
            yield field, 5, buf[i:i + 4]
            i += 4
        else:
            raise ValueError(f"unsupported wire type {wt} at offset {i}")


def signed(v):
    """Interpret a varint as a signed 64-bit integer (int32 negatives use 10 bytes)."""
    return v - (1 << 64) if v >= (1 << 63) else v


def packed_varints(buf):
    out = []
    i = 0
    n = len(buf)
    while i < n:
        v = 0
        shift = 0
        while True:
            c = buf[i]
            i += 1
            v |= (c & 0x7F) << shift
            if c < 0x80:
                break
            shift += 7
        out.append(v)
    return out


def packed_doubles(buf):
    a = array("d")
    a.frombytes(bytes(buf))
    if not _LITTLE:
        a.byteswap()
    return a


def text(v):
    return bytes(v).decode("utf-8", errors="replace")


def message(buf, spec):
    """Decode a message using spec = {field: (name, kind)}.

    kind is one of: int, sint, str, double, bool, msg:<callable>, map_str,
    map_msg:<callable>, packed_int, packed_double, repeated_str, repeated_msg:<callable>.
    Unknown fields are ignored. Repeated/map kinds collect into lists/dicts.
    """
    out = {}
    for f, wt, v in iter_fields(buf):
        entry = spec.get(f)
        if entry is None:
            continue
        name, kind = entry
        if kind == "int":
            out[name] = v if wt == 0 else v
        elif kind == "sint":
            out[name] = signed(v) if wt == 0 else v
        elif kind == "bool":
            out[name] = bool(v)
        elif kind == "str":
            out[name] = text(v)
        elif kind == "double":
            out[name] = v
        elif kind == "packed_int":
            out.setdefault(name, []).extend(packed_varints(v) if wt == 2 else [v])
        elif kind == "packed_double":
            out.setdefault(name, []).extend(packed_doubles(v) if wt == 2 else [v])
        elif kind == "repeated_str":
            out.setdefault(name, []).append(text(v))
        elif kind == "map_str":
            k = val = ""
            for ff, _, vv in iter_fields(v):
                if ff == 1:
                    k = text(vv)
                elif ff == 2:
                    val = text(vv)
            out.setdefault(name, {})[k] = val
        elif callable(kind):
            out[name] = kind(v)
        elif isinstance(kind, tuple) and kind[0] == "repeated":
            out.setdefault(name, []).append(kind[1](v))
        elif isinstance(kind, tuple) and kind[0] == "map":
            k = None
            val = None
            for ff, wwt, vv in iter_fields(v):
                if ff == 1:
                    k = text(vv) if wwt == 2 else signed(vv)
                elif ff == 2:
                    val = kind[1](vv)
            out.setdefault(name, {})[k] = val
    return out
