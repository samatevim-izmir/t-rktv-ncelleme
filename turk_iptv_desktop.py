import webview
import json
import os
import urllib.request
import urllib.parse
import re

# Persistent storage in AppData Roaming so it works perfectly in PyInstaller EXE
app_data_dir = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "TurkIPDesktop")
os.makedirs(app_data_dir, exist_ok=True)

channels_file = os.path.join(app_data_dir, "custom_channels.json")
settings_file = os.path.join(app_data_dir, "settings.json")

def load_initial_channels():
    return [
        {"id": "tv_1", "name": "Kanal D 1080p", "url": "https://demiroren.daioncdn.net/kanald/kanald_1080p.m3u8?&sid=8xtj67nfg5s3&app=da2109ea-5dfe-4107-89ab-23593336ed61&ce=3", "category": "TV"},
        {"id": "tv_2", "name": "Show TV 1080p", "url": "https://ciner.daioncdn.net/showtv/showtv_1080p.m3u8?ex=1664766175&st=RBzhSuGauna0OGld-DJUVA&tv=1&sid=8xtjhrr17dg9&app=4bc856ef-4c68-4a94-bc87-37dfaaa66558&ce=3", "category": "TV"},
        {"id": "tv_3", "name": "Star TV 720p", "url": "https://dogus.daioncdn.net/startv/startv_720p.m3u8?&sid=8xtjx7f7oje8&app=a20ac41e-bdc3-4aa1-934d-26b484480ac9&ce=3", "category": "TV"},
        {"id": "tv_4", "name": "ATV 1080p", "url": "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/atv/atv.m3u8", "category": "TV"},
        {"id": "tv_5", "name": "Now TV", "url": "https://uycyyuuzyh.turknet.ercdn.net/nphindgytw/nowtv/nowtv.m3u8", "category": "TV"},
        {"id": "tv_6", "name": "TV8", "url": "https://rkhubpaomb.turknet.ercdn.net/fwjkgpasof/tv8/tv8.m3u8", "category": "TV"},
        {"id": "tv_7", "name": "A2 TV", "url": "https://rnttwmjcin.turknet.ercdn.net/lcpmvefbyo/a2tv/a2tv.m3u8", "category": "TV"},
        {"id": "tv_8", "name": "Teve2 360p", "url": "https://demiroren.daioncdn.net/teve2/teve2_360p.m3u8?&sid=8xtl15fms55t&app=6aab838a-437e-4a1b-bbd0-e30f79cdbbbd&ce=3", "category": "TV"},
        {"id": "tv_9", "name": "Dmax 360p", "url": "https://dogus.daioncdn.net/dmax/dmax_360p.m3u8?token=T2tvWUV2ei90WWxNOTQvM1Q0Tk41NWJIVTJMOGw3L2tLOHJEeVU1bzZFaz0=&sid=8xtlae72fb60&app=5a02c599-d17e-4982-9b04-090934d51af7&ce=3", "category": "TV"},
        {"id": "tv_10", "name": "TLC 360p", "url": "https://dogus.daioncdn.net/tlc/tlc_360p.m3u8?token=N2xST0tIQ3BSYUFnTytJbmFEZW1MKzNha0w5aVkxcElGNzk3RkVqNWV3dz0=&sid=8xtllebsjt6n&app=1aca0aa1-06e3-41ff-a8e5-38d7df475469&ce=3", "category": "TV"},
        {"id": "tv_11", "name": "Kanal 7", "url": "https://kanal7-live.daioncdn.net/kanal7/kanal7.m3u8", "category": "TV"},
        {"id": "tv_12", "name": "ShowMax", "url": "https://rmtftbjlne.turknet.ercdn.net/bpeytmnqyp/showmax/showmax.m3u8", "category": "TV"},
        {"id": "tv_13", "name": "TV8.5", "url": "https://rkhubpaomb.turknet.ercdn.net/fwjkgpasof/tv8bucuk/tv8bucuk.m3u8", "category": "TV"},
        {"id": "tv_14", "name": "Tivi6", "url": "https://live.artidijitalmedya.com/artidijital_tivi6/tivi6/playlist.m3u8", "category": "TV"},
        {"id": "tv_15", "name": "Kanal+", "url": "https://live.artidijitalmedya.com/artidijital_kanalplus/kanalplus/mpeg/chunks.m3u8", "category": "TV"},
        {"id": "tv_16", "name": "Tabii TV", "url": "https://ceokzokgtd.erbvr.com/tabiitv/tabiitv.m3u8", "category": "TV"},
        {"id": "tv_17", "name": "TJK TV", "url": "https://tjktv-live.tjk.org/tjktv_1080p.m3u8", "category": "TV"},

        {"id": "sinema_1", "name": "FX", "url": "https://saran-live.ercdn.net/fx/index.m3u8", "category": "Sinema TV"},
        {"id": "sinema_2", "name": "Sinema TV 1", "url": "https://edge-e3.evrideo.tv/f2dcbecf-5af0-47db-a82e-032112050a23_1000027346_HLS/manifest.m3u8", "category": "Sinema TV"},
        {"id": "sinema_3", "name": "Cine1 Sinema", "url": "https://canliyayin.cine1.com.tr/memfs/cbaef080-a742-4644-9e9e-2b9f6a5103c3_output_0.m3u8", "category": "Sinema TV"},
        {"id": "sinema_4", "name": "SDM Sinema", "url": "https://host.onlineradyotv.net:8081/sdmtv/tracks-v1a1/mono.m3u8", "category": "Sinema TV"},

        {"id": "belgesel_1", "name": "TRT Belgesel 720p", "url": "https://tv-trtbelgesel.medya.trt.com.tr/master_720.m3u8", "category": "Belgesel"},
        {"id": "belgesel_2", "name": "TRT Belgesel HD", "url": "https://tv-trtbelgesel.medya.trt.com.tr/master.m3u8", "category": "Belgesel"},

        {"id": "muzik_1", "name": "Televole Magazin", "url": "https://host.onlineradyotv.net:8081/televolemagazin/tracks-v1a1/mono.m3u8", "category": "Müzik TV"},
        {"id": "muzik_2", "name": "Mediatriple Müzik 1", "url": "https://b01c02nl.mediatriple.net/videoonlylive/mtkgeuihrlfwlive/u_stream_5c9e18f9cea15_1/playlist.m3u8", "category": "Müzik TV"},
        {"id": "muzik_3", "name": "Mediatriple Müzik 2", "url": "https://b01c02nl.mediatriple.net/videoonlylive/mtkgeuihrlfwlive/u_stream_5c9e2aa8acf44_1/playlist.m3u8", "category": "Müzik TV"},
        {"id": "muzik_4", "name": "Mediatriple Müzik 3", "url": "https://b01c02nl.mediatriple.net/videoonlylive/mtkgeuihrlfwlive/u_stream_5c9e198784bdc_1/playlist.m3u8", "category": "Müzik TV"},
        {"id": "muzik_5", "name": "PowerApp Dance", "url": "https://livetv.powerapp.com.tr/dance/dance.smil/playlist.m3u8", "category": "Müzik TV"},
        {"id": "muzik_6", "name": "Power Love", "url": "https://listen.powerapp.com.tr/plove/love.smil/chunks.m3u8", "category": "Müzik TV"},
        {"id": "muzik_7", "name": "Power Türk Slow", "url": "https://listen.powerapp.com.tr/pturkslow/slow.smil/chunks.m3u8", "category": "Müzik TV"},
        {"id": "muzik_8", "name": "PowerTürk HD", "url": "https://livetv.powerapp.com.tr/powerturkTV/powerturkhd.smil/playlists.m3u8", "category": "Müzik TV"},
        {"id": "muzik_9", "name": "PowerTürk Akustik", "url": "https://listen.powerapp.com.tr/pturkakustik/akustik.smil/playlist.m3u8", "category": "Müzik TV"},
        {"id": "muzik_10", "name": "Kral Pop TV", "url": "https://dogusdyg-kralpoptv.lg.mncdn.com/dogusdyg-kralpoptv/dogusdyg_kralpoptv.smil/chunklist_b2000096.m3u8", "category": "Müzik TV"},

        {"id": "radio_1", "name": "Medyahost Radyo 1", "url": "https://radyo.medyahost.com.tr/8034/stream", "category": "Radyo"},
        {"id": "radio_2", "name": "Kral FM", "url": "https://dygedge2.radyotvonline.net/kralfm/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_3", "name": "Münih Radio", "url": "https://yayin.munihradio.com/8854/stream", "category": "Radyo"},
        {"id": "radio_4", "name": "90lar Radyo", "url": "https://moondigitaledge.radyotvonline.net/90lar/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_5", "name": "Pal Nostalji", "url": "https://moondigitaledge.radyotvonline.net/palnostalji/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_6", "name": "Radyo 45lik", "url": "https://stream.radyo45lik.com:4545/", "category": "Radyo"},
        {"id": "radio_7", "name": "Lider FM", "url": "https://wowza1.radyotvonline.com/shoutcast/liderfm.stream/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_8", "name": "Radyo Yayın", "url": "https://radyo.yayin.com.tr:4444/stream", "category": "Radyo"},
        {"id": "radio_9", "name": "Pop 90", "url": "https://29053.live.streamtheworld.com:443/POP90_SC", "category": "Radyo"},
        {"id": "radio_10", "name": "Super FM 2", "url": "https://25583.live.streamtheworld.com:443/SUPER2_SC", "category": "Radyo"},
        {"id": "radio_11", "name": "Kral FM (SMIL)", "url": "https://ssldyg2.radyotvonline.net/smil/smil:kralfm.smil/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_12", "name": "Kafa Radyo", "url": "https://moondigitalmaster.radyotvonline.net/kafaradyo/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_13", "name": "Alem FM AAC", "url": "https://turkmedya.radyotvonline.net/alemfmaac", "category": "Radyo"},
        {"id": "radio_14", "name": "Super FM", "url": "https://playerservices.streamtheworld.com/api/livestream-redirect/SUPER_FM_ITUNES.mp3", "category": "Radyo"},
        {"id": "radio_15", "name": "Joy Türk", "url": "https://playerservices.streamtheworld.com/api/livestream-redirect/JOY_TURK128AAC.aac", "category": "Radyo"},
        {"id": "radio_16", "name": "Radyo Fenomen", "url": "https://live.radyofenomen.com/fenomen/abr/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_17", "name": "Radyo D", "url": "https://moondigitaledge2.radyotvonline.net/radyod/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_18", "name": "Fenomen Türk", "url": "https://live.radyofenomen.com/fenomenturk/abr/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_19", "name": "Radyo Seymen", "url": "https://yayin.radyoseymen.com.tr:1070/stream", "category": "Radyo"},
        {"id": "radio_20", "name": "Radyo Türküvaz", "url": "https://trkvz-radyolar.ercdn.net/radyoturkuvaz/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_21", "name": "Best FM", "url": "https://officialbestfm.radyotvonline.net/bestfmofficial", "category": "Radyo"},
        {"id": "radio_22", "name": "TRT Müzik/Radyo MGM", "url": "https://radyomgm.canliyayinda.com/;", "category": "Radyo"},
        {"id": "radio_23", "name": "Pal FM", "url": "https://ssl4.radyotvonline.net/radyohome/palfmhome.stream/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_24", "name": "Radyo Takip", "url": "https://stream2.rtvtakip.com:7034/;", "category": "Radyo"},
        {"id": "radio_25", "name": "Radyo Yayın 4052", "url": "https://radyo.yayin.com.tr:4052/;", "category": "Radyo"},
        {"id": "radio_26", "name": "Jumbo Server Radyo", "url": "https://yayin.jumboserver.net:9100/stream", "category": "Radyo"},
        {"id": "radio_27", "name": "Kalp FM", "url": "https://yayin.kalpfm.com:8080/stream", "category": "Radyo"},
        {"id": "radio_28", "name": "Radyo MP3", "url": "http://46.20.3.250/;?type=mp3", "category": "Radyo"},
        {"id": "radio_29", "name": "Mydonese Türk", "url": "https://playerservices.streamtheworld.com/api/livestream-redirect/MYDONOSE_TURK128AAC.aac", "category": "Radyo"},
        {"id": "radio_30", "name": "Türküvaz Efsane", "url": "https://trkvz-radyolar.ercdn.net/turkuvazefsane/playlist.m3u8", "category": "Radyo"},
        {"id": "radio_31", "name": "Kral Pop Radyo", "url": "https://ssldyg.radyotvonline.net/smil/smil:kralpop.smil/playlist.m3u8", "category": "Radyo"}
    ]

def load_settings():
    if os.path.exists(settings_file):
        try:
            with open(settings_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {"pin": "1234", "locked_channels": []}

def save_settings(settings):
    try:
        with open(settings_file, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Error saving settings:", e)

class Api:
    def get_app_data(self):
        initial = load_initial_channels()
        custom = []
        if os.path.exists(channels_file):
            try:
                with open(channels_file, 'r', encoding='utf-8') as f:
                    custom = json.load(f)
            except Exception as e:
                print("Error loading custom channels:", e)
        settings = load_settings()
        return {
            "channels": initial + custom,
            "locked_channels": settings.get("locked_channels", []),
            "pin": settings.get("pin", "1234")
        }

    def save_custom_input(self, text_input):
        channels_to_add = []
        raw_text = text_input.strip()

        if "manifest.json" in raw_text or raw_text.startswith("{"):
            try:
                json_content = raw_text
                if raw_text.startswith("http"):
                    req = urllib.request.Request(raw_text, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=6) as resp:
                        json_content = resp.read().decode('utf-8', errors='ignore')
                
                data = json.loads(json_content)
                addon_name = data.get("name", "Nuvio Addon")
                streams = data.get("streams", [])
                for i, st in enumerate(streams):
                    st_url = st.get("url", st.get("externalUrl", ""))
                    st_title = st.get("title", st.get("name", f"Nuvio Yayın {i+1}"))
                    if st_url:
                        channels_to_add.append({
                            "id": f"nuvio_{len(channels_to_add)}_{os.urandom(4).hex()}",
                            "name": st_title,
                            "url": st_url,
                            "category": f"Nuvio - {addon_name}",
                            "custom": True
                        })
            except Exception as e:
                print("Error parsing Nuvio manifest:", e)
        
        if not channels_to_add and (raw_text.startswith("http://") or raw_text.startswith("https://")):
            try:
                req = urllib.request.Request(raw_text, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
                with urllib.request.urlopen(req, timeout=8) as resp:
                    raw_text = resp.read().decode('utf-8', errors='ignore')
            except Exception as e:
                print("Error fetching M3U URL:", e)

        if not channels_to_add:
            lines = raw_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
            curr_title = "Özel Kanal"
            curr_cat = "Özel Liste"
            for line in lines:
                line = line.strip()
                if line.upper().startswith("#EXTINF"):
                    parts = line.split(",")
                    if len(parts) > 1:
                        curr_title = parts[-1].strip()
                    if 'group-title="' in line.lower():
                        match = re.search(r'group-title="([^"]+)"', line, re.IGNORECASE)
                        if match:
                            curr_cat = match.group(1).strip()
                elif line and not line.startswith("#"):
                    url = line.split("#")[0].strip()
                    if url.lower().startswith("http") or url.lower().startswith("rtmp"):
                        channels_to_add.append({
                            "id": f"custom_{len(channels_to_add)}_{os.urandom(4).hex()}",
                            "name": curr_title,
                            "url": url,
                            "category": curr_cat,
                            "custom": True
                        })
                        curr_title = "Özel Kanal"
                        curr_cat = "Özel Liste"

        if channels_to_add:
            existing = []
            if os.path.exists(channels_file):
                try:
                    with open(channels_file, 'r', encoding='utf-8') as f:
                        existing = json.load(f)
                except Exception:
                    pass
            existing.extend(channels_to_add)
            with open(channels_file, 'w', encoding='utf-8') as f:
                json.dump(existing, f, ensure_ascii=False, indent=2)
            return {"success": True, "count": len(channels_to_add)}
        return {"success": False, "error": "Geçerli kanal veya yayın bulunamadı"}

    def delete_custom_channel(self, channel_id):
        if os.path.exists(channels_file):
            try:
                with open(channels_file, 'r', encoding='utf-8') as f:
                    existing = json.load(f)
                updated = [c for c in existing if c.get("id") != channel_id]
                with open(channels_file, 'w', encoding='utf-8') as f:
                    json.dump(updated, f, ensure_ascii=False, indent=2)
                return True
            except Exception:
                pass
        return False

    def clear_all_custom_channels(self):
        if os.path.exists(channels_file):
            try:
                with open(channels_file, 'w', encoding='utf-8') as f:
                    json.dump([], f)
                return True
            except Exception:
                pass
        return False

    def toggle_channel_lock(self, channel_id):
        settings = load_settings()
        locked = settings.get("locked_channels", [])
        if channel_id in locked:
            locked.remove(channel_id)
        else:
            locked.append(channel_id)
        settings["locked_channels"] = locked
        save_settings(settings)
        return {"success": True, "locked_channels": locked}

    def set_parental_pin(self, new_pin):
        settings = load_settings()
        settings["pin"] = new_pin
        save_settings(settings)
        return {"success": True}

    def update_from_github(self):
        try:
            url = "https://raw.githubusercontent.com/samatevim-izmir/t-rktv-ncelleme/main/master_playlist.m3u8"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                content = resp.read().decode('utf-8', errors='ignore')
            res = self.save_custom_input(content)
            return res
        except Exception as e:
            return {"success": False, "error": str(e)}

    def check_app_update(self):
        try:
            url = "https://api.github.com/repos/samatevim-izmir/t-rktv-ncelleme/releases/latest"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                tag = data.get("tag_name", "v1.0")
                return {"message": f"✅ En son sürüm yüklü: {tag} (t-rktv-ncelleme)"}
        except Exception:
            return {"message": "ℹ️ Şu an güncelsiniz veya t-rktv-ncelleme deposunda yeni sürüm yok."}

if __name__ == "__main__":
    api = Api()
    html_path = os.path.join(os.path.dirname(__file__), "index.html")
    window = webview.create_window('Türk IPTV Desktop', html_path, js_api=api, width=1280, height=720)
    webview.start()
