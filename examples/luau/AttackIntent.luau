--!strict
-- Pure validation example, not a complete combat service.
export type Intent = { attackId: string, sequence: number }
local allowed: {[string]: boolean} = {Light = true, Heavy = true}
local function parse(raw: unknown): Intent?
    if type(raw) ~= "table" then return nil end
    local t = raw :: {[string]: unknown}
    local count = 0
    for key in pairs(t) do
        count += 1
        if count > 2 or (key ~= "attackId" and key ~= "sequence") then return nil end
    end
    local id, sequence = t.attackId, t.sequence
    if type(id) ~= "string" or #id > 16 or not allowed[id] then return nil end
    if type(sequence) ~= "number" or sequence ~= sequence or sequence < 0 or sequence > 2147483647 or sequence % 1 ~= 0 then
        return nil
    end
    return {attackId = id, sequence = sequence}
end
-- Caller must separately rate-limit, authorize state, reject replay, and
-- calculate hit results on server-owned state. Never treat parsing as authorization.
return parse
