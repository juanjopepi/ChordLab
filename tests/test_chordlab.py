from pathlib import Path
import shutil
import pytest
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as playwright:
        system_chromium = (
            shutil.which("chromium")
            or shutil.which("chromium-browser")
            or shutil.which("google-chrome")
        )
        launch_options = {"headless": True}
        if system_chromium:
            launch_options["executable_path"] = system_chromium
            launch_options["args"] = ["--no-sandbox"]
        browser = playwright.chromium.launch(**launch_options)
        yield browser
        browser.close()


def app_html_with_base():
    html = HTML.read_text(encoding="utf-8")
    return html.replace("<head>", '<head><base href="https://example.test/">', 1)


def route_warm_pad_sample(page):
    page.route(
        "**/assets/warm-pad-c4-loop.wav",
        lambda route: route.fulfill(
            path=str(ROOT / "assets" / "warm-pad-c4-loop.wav"),
            content_type="audio/wav",
            headers={"Access-Control-Allow-Origin": "*"},
        ),
    )


def open_app(browser, errors):
    page = browser.new_page(accept_downloads=True)
    page.on("pageerror", lambda error: errors.append(f"pageerror: {error}"))
    page.on(
        "console",
        lambda message: errors.append(f"console: {message.text}")
        if message.type == "error"
        else None,
    )
    route_warm_pad_sample(page)
    page.set_content(app_html_with_base(), wait_until="domcontentloaded")
    page.wait_for_timeout(100)
    return page


def test_catalogue_and_inversions(browser):
    errors = []
    page = open_app(browser, errors)

    options = page.locator("#presetTypeSelect option").all()
    assert len(options) >= 60
    assert page.locator("#presetTypeSelect optgroup").count() >= 4

    for option in options:
        page.locator("#presetTypeSelect").select_option(option.get_attribute("value"))
        inversion_options = page.locator("#presetInversionSelect option").all()
        assert len(inversion_options) >= 2
        for inversion in inversion_options:
            page.locator("#presetInversionSelect").select_option(
                inversion.get_attribute("value")
            )
            preview = page.locator("#presetPreview").inner_text()
            assert preview and "|" in preview

    if errors:
        pytest.fail("Errores del navegador: " + "\n".join(errors))


def test_inversion_presets_and_midi_roundtrip(browser, tmp_path):
    errors = []
    page = open_app(browser, errors)

    options = page.locator("#presetTypeSelect option").all()
    c7b9 = next(
        option
        for option in options
        if option.inner_text().startswith(
            "7(b9) — Séptima dominante con novena bemol"
        )
    )
    page.locator("#presetRootSelect").select_option("0")
    page.locator("#presetTypeSelect").select_option(c7b9.get_attribute("value"))
    e_bass = next(
        option
        for option in page.locator("#presetInversionSelect option").all()
        if "E en el bajo" in option.inner_text()
    )
    page.locator("#presetInversionSelect").select_option(e_bass.get_attribute("value"))
    page.locator("#presetOctaveSelect").select_option("4")
    page.locator("#loadPresetBtn").click()
    assert page.locator("#chordName").inner_text() == "C7(b9)/E"
    assert page.locator("#selectedNotes").inner_text().splitlines() == [
        "E4", "G4", "A♯4", "C5", "C♯5"
    ]
    page.locator("#addPresetBtn").click()

    major = next(
        option
        for option in options
        if option.inner_text().startswith("Mayor — Mayor")
    )
    page.locator("#presetRootSelect").select_option("5")
    page.locator("#presetTypeSelect").select_option(major.get_attribute("value"))
    a_bass = next(
        option
        for option in page.locator("#presetInversionSelect option").all()
        if "A en el bajo" in option.inner_text()
    )
    page.locator("#presetInversionSelect").select_option(a_bass.get_attribute("value"))
    page.locator("#addPresetBtn").click()

    assert [
        item.inner_text() for item in page.locator(".seq-name").all()
    ] == ["C7(b9)/E", "F/A"]

    midi_path = tmp_path / "chordlab-roundtrip.mid"
    with page.expect_download() as download_info:
        page.locator("#exportMidiBtn").click()
    download_info.value.save_as(midi_path)
    midi_bytes = midi_path.read_bytes()
    assert midi_bytes.startswith(b"MThd")
    assert midi_bytes.count(b"MTrk") >= 2

    imported = open_app(browser, errors)
    imported.locator("#midiFileInput").set_input_files(str(midi_path))
    imported.wait_for_timeout(200)
    assert [
        item.inner_text() for item in imported.locator(".seq-name").all()
    ] == ["C7(b9)/E", "F/A"]

    if errors:
        pytest.fail("Errores del navegador: " + "\n".join(errors))


def test_preset_search_symbols_descriptions_and_family_filters(browser):
    errors = []
    page = open_app(browser, errors)

    search = page.locator("#presetSearchInput")
    results = page.locator(".preset-search-result")

    # Full chord symbol, including root, altered extension and slash-bass.
    search.fill("C7(b9)/E")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "C7(b9)/E"
    results.first.click()
    assert "C7(b9)/E" in page.locator("#presetPreview").inner_text()
    assert "E4" in page.locator("#presetPreview").inner_text()

    # A slash chord without suffix means the ordinary major triad in inversion.
    search.fill("F/A")
    assert results.count() == 1
    assert results.first.inner_text().splitlines()[0] == "F/A"
    results.first.click()
    assert "F/A" in page.locator("#presetPreview").inner_text()

    # Spanish solfege and descriptive chord vocabulary.
    search.fill("Do menor séptima")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "Cm7"

    page.locator("#presetRootSelect").select_option("0")
    search.fill("C dominante b9")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "C7(b9)"

    # Symbol-only queries and quick filters remain available.
    search.fill("maj7")
    assert results.count() >= 1
    assert any("maj7" in item.inner_text().splitlines()[0] for item in results.all())

    # Common diminished/augmented shorthand symbols.
    search.fill("Cdim7")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "Cdim7"
    search.fill("C°7")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "Cdim7"
    search.fill("Cø7")
    assert results.count() >= 1
    assert results.first.inner_text().splitlines()[0] == "Cm7(b5)"

    search.fill("")
    page.locator("#presetSearchFamilySelect").select_option(label="Voicings incompletos")
    assert results.count() >= 1
    assert "Voicings incompletos" in page.locator("#presetSearchMeta").inner_text()

    # The full original catalogue stays accessible and is not truncated.
    assert page.locator("#presetTypeSelect option").count() >= 60

    if errors:
        pytest.fail("Errores del navegador: " + "\n".join(errors))


def test_audio_activation_and_playback(browser):
    errors = []
    page = open_app(browser, errors)

    page.locator("#audioTestBtn").click()
    page.wait_for_function(
        "document.querySelector('#audioStatus').textContent.includes('Audio activo') "
        "|| document.querySelector('#audioStatus').textContent.includes('no se pudo') "
        "|| document.querySelector('#audioStatus').textContent.includes('bloqueado')",
        timeout=4000,
    )
    status = page.locator("#audioStatus").inner_text()
    assert "Audio activo (running)" in status, status

    page.locator("#presetRootSelect").select_option("0")
    page.locator("#addPresetBtn").click()
    page.locator("#playProgressionBtn").click()
    page.wait_for_function(
        "document.querySelector('#audioStatus').textContent.includes('Audio running')",
        timeout=4000,
    )
    page.locator("#stopBtn").click()

    if errors:
        pytest.fail("Errores del navegador: " + "\n".join(errors))


def test_audio_activation_with_mobile_touch_emulation(browser):
    errors = []
    context = browser.new_context(
        viewport={"width": 390, "height": 844},
        is_mobile=True,
        has_touch=True,
        accept_downloads=True,
    )
    page = context.new_page()
    page.on("pageerror", lambda error: errors.append(f"pageerror: {error}"))
    page.on(
        "console",
        lambda message: errors.append(f"console: {message.text}")
        if message.type == "error"
        else None,
    )
    route_warm_pad_sample(page)
    page.set_content(app_html_with_base(), wait_until="domcontentloaded")
    page.locator("#audioTestBtn").tap()
    page.wait_for_function(
        "document.querySelector('#audioStatus').textContent.includes('Audio activo') "
        "|| document.querySelector('#audioStatus').textContent.includes('no se pudo') "
        "|| document.querySelector('#audioStatus').textContent.includes('bloqueado')",
        timeout=4000,
    )
    status = page.locator("#audioStatus").inner_text()
    assert "Audio activo (running)" in status, status
    if errors:
        pytest.fail("Errores del navegador móvil simulado: " + "\n".join(errors))
    context.close()



def test_warm_pad_sample_loads_and_schedules_polyphonic_sources(browser):
    errors = []
    page = browser.new_page(accept_downloads=True)
    page.on("pageerror", lambda error: errors.append(f"pageerror: {error}"))
    page.on(
        "console",
        lambda message: errors.append(f"console: {message.text}")
        if message.type == "error"
        else None,
    )
    route_warm_pad_sample(page)
    page.set_content(app_html_with_base(), wait_until="domcontentloaded")
    # Build and add a C major chord using the existing preset library.
    page.locator("#presetRootSelect").select_option("0")
    page.locator("#addPresetBtn").click()
    page.locator("#instrumentSelect").select_option("warmPad")

    with page.expect_response("**/assets/warm-pad-c4-loop.wav") as sample_response:
        page.locator("#playProgressionBtn").click()
    response = sample_response.value
    assert response.status == 200
    assert "audio/wav" in response.headers.get("content-type", "") or "audio/x-wav" in response.headers.get("content-type", "")

    page.wait_for_function(
        "document.querySelector('#audioStatus').textContent.includes('Warm Pad · Muestra C4')",
        timeout=5000,
    )
    assert "Audio running" in page.locator("#audioStatus").inner_text()
    page.locator("#stopBtn").click()

    if errors:
        pytest.fail("Errores del navegador: " + "\n".join(errors))
