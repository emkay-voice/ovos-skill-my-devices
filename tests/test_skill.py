"""The skill and the real sync plugin on one fake bus: what it says when
the device is alone, in a group, or cannot reach the others."""
import re
from pathlib import Path

import pytest
from ovos_utils.fakebus import FakeBus

from ovos_phal_plugin_sync import SyncPlugin
from ovos_skill_my_devices import MyDevicesSkill

ROOT = Path(__file__).resolve().parents[1]


class Bus(FakeBus):
    def __init__(self):
        super().__init__()
        self.sent = []

    def emit(self, message):
        self.sent.append(message)
        super().emit(message)


def device(tmp_path, name, bus=None):
    home = tmp_path / name
    (home / "skills").mkdir(parents=True)
    (home / "mycroft.conf").write_text("{}")
    d = SyncPlugin(bus=bus or Bus(), config={}, state=home / "state", settings_dir=home / "skills",
                   user_config=str(home / "mycroft.conf"), auto=False)
    d._installed = lambda: ({}, {})
    return d


@pytest.fixture
def setup(tmp_path):
    bus = Bus()
    here = device(tmp_path, "here", bus)
    skill = MyDevicesSkill(bus=bus, skill_id="ovos-skill-my-devices.emkay-voice")
    said = []
    skill.speak_dialog = lambda name, data=None, **kw: said.append((name, data or {}))
    storage = {"type": "folder", "path": str(tmp_path / "storage")}
    return here, skill, said, storage, tmp_path


def join(setup, *names):
    here, skill, said, storage, tmp_path = setup
    from ovos_bus_client.message import Message
    here.bus.emit(Message("ovos.sync.setup", dict(storage, name="Bedroom")))
    code = here.join_code()
    others = []
    for n in names:
        o = device(tmp_path, n)
        o.bus.emit(Message("ovos.sync.join", {"code": code, "name": n}))
        o.sync()
        others.append(o)
    here.sync()
    return others


def test_alone_it_says_where_to_set_it_up(setup):
    here, skill, said, *_ = setup
    skill.handle_devices(None)
    assert said == [("alone", {})]


def test_the_others_by_name(setup):
    here, skill, said, *_ = setup
    join(setup, "Living room", "Work PC")
    skill.handle_devices(None)
    assert said[-1][0] == "devices" and said[-1][1]["count"] == 2
    assert said[-1][1]["names"] == "Living room and Work PC"


def test_sync_now_and_when_it_last_did(setup):
    here, skill, said, *_ = setup
    join(setup, "Work PC")
    skill.handle_sync_now(None)
    assert [s[0] for s in said] == ["syncing", "synced"]
    assert said[-1][1]["others"] == "Work PC"
    skill.handle_last_sync(None)
    assert said[-1] == ("last_sync", {"when": "just now"})


def test_offline_is_said_kindly(setup):
    here, skill, said, *_ = setup
    join(setup, "Work PC")
    here.state["storage"] = {"type": "folder", "path": "/proc/not/here"}
    skill.handle_sync_now(None)
    assert said[-1][0] == "offline"


def test_every_language_has_every_file_and_the_same_values():
    # others come one file at a time from OVOS Localize and may be partial
    langs = ["ca-ES", "da-DK", "de-DE", "en-US", "es-ES", "eu-ES", "fr-FR", "gl-ES", "it-IT", "nb-NO", "nl-NL",
             "pt-BR", "pt-PT", "sv-SE"]
    english = {p.name: p.read_text() for p in (ROOT / "locale/en-US").iterdir()}
    for lang in langs:
        files = {p.name: p.read_text() for p in (ROOT / "locale" / lang).iterdir()}
        assert set(files) == set(english), lang
        for name, text in files.items():
            if name.endswith(".dialog"):
                assert set(re.findall(r"\{\w+\}", text)) == set(re.findall(r"\{\w+\}", english[name])), (lang, name)
