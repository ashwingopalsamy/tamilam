# Tamilam. `make` builds the fonts from sources/ in a fresh clone; it needs uv (https://docs.astral.sh/uv).
UV ?= uv
BIN := .venv/bin
FONT := fonts/variable/Tamilam[wght].ttf
# the build date is that of the last change to the sources, so that the same sources always give the same file
export SOURCE_DATE_EPOCH ?= $(or $(shell git log -1 --format=%ct -- sources scripts requirements.txt 2>/dev/null),$(shell date +%s))

.PHONY: build test clean

# make: fonts/variable and fonts/webfonts
build: .venv/.ready
	PATH="$(CURDIR)/$(BIN):$$PATH" $(BIN)/gftools builder sources/config.yaml
	rm -f build.ninja

.venv/.ready: requirements.txt
	$(UV) venv --python 3.12 --allow-existing .venv
	$(UV) pip sync --python $(BIN)/python requirements.txt
	touch $@

# make test: Google Fonts' own checks (needs Fontspector, https://github.com/fonttools/fontspector)
test:
	fontspector --profile googlefonts --loglevel warn --succinct "$(FONT)"

clean:
	rm -rf .venv build.ninja
