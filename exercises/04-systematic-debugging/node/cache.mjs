export class TTLCache {
  constructor(defaultTtlSeconds = 60.0, clock = () => Date.now() / 1000) {
    this.defaultTtl = defaultTtlSeconds;
    this.clock = clock;
    this._store = new Map();
  }

  set(key, value, ttlSeconds = null) {
    const ttl = ttlSeconds !== null ? ttlSeconds : this.defaultTtl;
    const now = this.clock();
    // Bug: Units mismatch! ttl is in seconds, but multiplied by 1000 assuming milliseconds
    const expiresAt = now + (ttl * 1000);
    this._store.set(key, { value, expiresAt });
  }

  get(key) {
    if (!this._store.has(key)) {
      return undefined;
    }
    const { value, expiresAt } = this._store.get(key);
    const now = this.clock();
    if (now >= expiresAt) {
      this._store.delete(key);
      return undefined;
    }
    return value;
  }

  size() {
    const now = this.clock();
    for (const [key, entry] of this._store.entries()) {
      if (now >= entry.expiresAt) {
        this._store.delete(key);
      }
    }
    return this._store.size;
  }
}
