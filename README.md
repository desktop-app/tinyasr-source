# tinyasr-source

The part of [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr) that
Telegram Desktop builds: `Cargo.toml`, `include` and `src`, with the license.
The models and the web build stay upstream: Telegram Desktop downloads the
models it needs at run time, so the repository doesn't carry them, and a clone
of this one takes a few hundred kilobytes instead of gigabytes.

Each upstream revision is one commit here, which names it in its subject.

## Moving to another revision

```
python3 sync.py <upstream revision>
git push origin main
```

Then move the `Telegram/ThirdParty/tinyasr` submodule in tdesktop to the new
commit.
