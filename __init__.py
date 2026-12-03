"""My devices: talk to the assistant about the other devices it shares with.

The devices are synced, not connected (ovos-PHAL-plugin-sync): each looks
for news from the others every minute when it can. This skill lets you ask
it to look now, and tells how it stands:

- "sync with my other devices" / "get the news from my devices"
- "when did you last sync?" / "are you in step with the others?"
- "which devices are you together with?"

Everything goes through the plugin's messages on the bus
(ovos.sync.status, ovos.sync.now); without the plugin, it says so.
"""
import time

from ovos_bus_client.message import Message
from ovos_utils import classproperty
from ovos_utils.process_utils import RuntimeRequirements
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill

ASK_TIMEOUT = 5
#: a sync asked for by voice may take a while (a slow storage, a phone)
SYNC_TIMEOUT = 30


class MyDevicesSkill(OVOSSkill):

    @classproperty
    def runtime_requirements(self):
        # works offline too: it then says it cannot reach the others
        return RuntimeRequirements(internet_before_load=False, network_before_load=False,
                                   requires_internet=False, requires_network=False, no_internet_fallback=True,
                                   no_network_fallback=True)

    def _ask(self, msg_type, timeout=ASK_TIMEOUT, **data):
        answer = self.bus.wait_for_response(Message(msg_type, data), f"{msg_type}.response", timeout=timeout)
        return answer.data if answer else None

    def _names(self, names):
        names = list(names)
        if len(names) < 2:
            return "".join(names)
        return f"{', '.join(names[:-1])} {self.resources.render_dialog('and')} {names[-1]}"

    def _others(self, status):
        return [d["name"] for d in status.get("devices", []) if not d.get("me") and d.get("kind", "device") == "device"]

    def _status(self):
        """The plugin's status, or None after saying why there is none."""
        status = self._ask("ovos.sync.status")
        if status is None:
            self.speak_dialog("no_plugin")
        elif not status.get("joined"):
            self.speak_dialog("alone")
            return None
        return status

    def _ago(self, seconds):
        minutes = int(max(0, time.time() - seconds) // 60)
        if minutes < 1:
            return self.resources.render_dialog("ago_now")
        if minutes < 120:
            return self.resources.render_dialog("ago_minutes", {"n": minutes})
        return self.resources.render_dialog("ago_hours", {"n": minutes // 60})

    @intent_handler("sync_now.intent")
    def handle_sync_now(self, message):
        if self._status() is None:
            return
        self.speak_dialog("syncing")
        status = self._ask("ovos.sync.now", timeout=SYNC_TIMEOUT)
        if status is None or status.get("state") == "offline":
            self.speak_dialog("offline")
        elif self._others(status):
            self.speak_dialog("synced", {"others": self._names(self._others(status))})
        else:
            self.speak_dialog("devices_none")

    @intent_handler("last_sync.intent")
    def handle_last_sync(self, message):
        status = self._status()
        if status is None:
            return
        if status.get("state") == "offline":
            self.speak_dialog("offline")
        elif status.get("last"):
            self.speak_dialog("last_sync", {"when": self._ago(status["last"])})
        else:
            self.speak_dialog("not_yet")

    @intent_handler("devices.intent")
    def handle_devices(self, message):
        status = self._status()
        if status is None:
            return
        others = self._others(status)
        if not others:
            self.speak_dialog("devices_none")
        else:
            self.speak_dialog("devices", {"count": len(others), "names": self._names(others)})
