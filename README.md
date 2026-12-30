# PeachyCad Homebrew Tap

Install [openui-index](https://github.com/PeachyCad/openui-index) and optionally register its agent skill.

```sh
brew install peachycad/tap/openui-index
openui-index skill install
openui-index search workout --tag Swipe
```

The sync workflow checks the latest published CLI release hourly. It checks the release asset digest and tests the formula on macOS before updating it. Maintainers can also run the workflow manually. The tap does not store Open UI data.
