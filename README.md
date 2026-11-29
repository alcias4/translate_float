#### app

##

hf auth login

require :
# for windows 
0. irm https://ollama.com/install.ps1 | iex 
# linux or mac
1. curl -fsSL https://ollama.com/install.sh | sh
2. ❯ ollama run hf.co/Menterium/translategemma-4b-it-GGUF:Q8_0

## for wayland 
3. sudo pacman -S wl-clipboard
4. sudo pacman -S espeak-ng 

# create executable 

flet pack src/main.py \
    --name Translator_camilo \
    --add-data "src/assets:assets" \
    --yes \
    -- --paths . --clean

uv run flet pack src/main.py `
    --name Translator_camilo `
    --product-name "Translator Camilo" `
    --file-description "AI Desktop Translator" `
    --file-version "0.2.0.0" `
    --product-version "0.2.0" `
    --icon src/assets/translator_icon.ico `
    --onedir `
    --add-data "src/assets:assets" `
    --yes `
    -- --paths src `
    --collect-all ptts `
    --copy-metadata ptts `
    --clean `
    --log-level INFO

## 2. parts

1. mkdir -p dist/Translator_camilo/_internal/espeakng_loader
2. cp -a .venv/lib/python3.15/site-packages/espeakng_loader/. \
    dist/Translator_camilo/_internal/espeakng_loader/
# windows 

uv run flet pack src/main.py `
    --name Translator_v2 `
    --product-name "Translator Camilo" `
    --file-description "AI Translator" `
    --icon src/assets/translator_icon.ico `
    --onedir `
    --add-data "src/assets:assets" `
    --yes `
    -- --paths src `
    --collect-all ptts `
    --copy-metadata ptts `
    --clean `
    --log-level INFO

# upgrade

uv sync --upgrade-package flet --upgrade-package flet-cli --upgrade-package flet-desktop