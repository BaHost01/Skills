--!strict
-- Server-side, per-actor/action limiter. Instantiate per policy; call Remove on leave.
export type Bucket = { tokens: number, updated: number }
export type Limiter = {
    Allow: (self: Limiter, key: string) -> boolean,
    Remove: (self: Limiter, key: string) -> (),
}
local TokenBucket = {}
function TokenBucket.new(capacity: number, refillPerSecond: number, clock: () -> number): Limiter
    assert(capacity >= 1 and capacity < math.huge)
    assert(refillPerSecond > 0 and refillPerSecond < math.huge)
    local buckets: {[string]: Bucket} = {}
    local self: Limiter = {
        Allow = function(_, key)
            local now = clock()
            local bucket = buckets[key]
            if not bucket then
                bucket = {tokens = capacity, updated = now}
                buckets[key] = bucket
            end
            local elapsed = math.max(0, now - bucket.updated)
            bucket.updated = math.max(now, bucket.updated)
            bucket.tokens = math.min(capacity, bucket.tokens + elapsed * refillPerSecond)
            if bucket.tokens < 1 then return false end
            bucket.tokens -= 1
            return true
        end,
        Remove = function(_, key)
            buckets[key] = nil
        end,
    }
    return self
end
return TokenBucket
