--!strict
-- Example compact fixed-size cosmetic message; never carries critical state.
export type Cue = { id: number, sequence: number, position: Vector3 }
local SIZE = 15
local function finite(n: number): boolean
    return n == n and math.abs(n) <= 1000000
end
local function encode(cue: Cue): buffer?
    if cue.id % 1 ~= 0 or cue.id < 0 or cue.id > 255 then return nil end
    if cue.sequence % 1 ~= 0 or cue.sequence < 0 or cue.sequence > 65535 then return nil end
    local p = cue.position
    if not (finite(p.X) and finite(p.Y) and finite(p.Z)) then return nil end
    local b = buffer.create(SIZE)
    buffer.writeu8(b, 0, cue.id)
    buffer.writeu16(b, 1, cue.sequence)
    buffer.writef32(b, 3, p.X)
    buffer.writef32(b, 7, p.Y)
    buffer.writef32(b, 11, p.Z)
    return b
end
local function decode(raw: unknown): Cue?
    if typeof(raw) ~= "buffer" then return nil end
    local b = raw :: buffer
    if buffer.len(b) ~= SIZE then return nil end
    local x, y, z = buffer.readf32(b, 3), buffer.readf32(b, 7), buffer.readf32(b, 11)
    if not (finite(x) and finite(y) and finite(z)) then return nil end
    return {id = buffer.readu8(b, 0), sequence = buffer.readu16(b, 1), position = Vector3.new(x, y, z)}
end
-- Application still validates allowed cue IDs, relevance, and ordering policy.
return {encode = encode, decode = decode}
