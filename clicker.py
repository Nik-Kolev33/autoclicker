import mouse
import time
import keyboard
import threading
import dearpygui.dearpygui as dpg

selected_hotkey = {"key": "k"}
hotkey_binding_handle = {"handle": None}
start_cps = 10
clicking = False
hold_listener = False


def toggle():
    global clicking, hold_listener
    key = selected_hotkey["key"]
    selected_button = dpg.get_value("selected_radio")
    cps = dpg.get_value("custom_cps")
    delay = 1 / cps
    if selected_button == "toggle":
        clicking = not clicking
        def click_loop():
            while clicking:
                mouse.click()
                time.sleep(delay)
        threading.Thread(target=click_loop, daemon=True).start()
    else:
        if not hold_listener:
            def on_hold(event):
                global clicking
                if not clicking:
                    clicking = True
                    def click_loop():
                        while clicking and keyboard.is_pressed(key):
                            mouse.click()
                            time.sleep(delay)
                    threading.Thread(daemon=True, target=click_loop).start()
            def on_release(event):
                global clicking
                clicking = False
            keyboard.on_press_key(key, on_hold)
            keyboard.on_release_key(key, on_release)
            hold_listener = True

def toggle_click():
    threading.Thread(target=toggle, daemon=True).start()

def no_cps(sender, data):
    if data <= 0:
        dpg.set_value(sender, 1)
    elif data > 100:
        dpg.set_value(sender, 100)

def hotkey_listen():
    def listen():
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN:
            new_key = event.name
            selected_hotkey["key"] = new_key
            dpg.set_value("hotkey_text", f"Hotkey set to {new_key}")
            dpg.configure_item("start_button", label=f"Press {new_key} to start!")

            keyboard.unhook_all()

            # Rebind the new key
            keyboard.on_press_key(new_key, lambda _: toggle_click())
    threading.Thread(target=listen, daemon=True).start()
dpg.create_context()

with dpg.font_registry():
    default_font = dpg.add_font("C:/Users/Enterprise/Desktop/jutoclicker/Minecraftia.ttf", 24)

with dpg.theme() as minecraft_theme:
    with dpg.theme_component(dpg.mvAll):
        dpg.add_theme_color(dpg.mvThemeCol_WindowBg, (64, 64, 64, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ChildBg, (64, 64, 64, 255))
        dpg.add_theme_color(dpg.mvThemeCol_PopupBg, (32, 32, 32, 240))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 255, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TextDisabled, (128, 128, 128, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Button, (85, 85, 85, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (100, 100, 100, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (120, 120, 120, 255))
        dpg.add_theme_color(dpg.mvThemeCol_FrameBg, (70, 70, 70, 255))
        dpg.add_theme_color(dpg.mvThemeCol_FrameBgHovered, (85, 85, 85, 255))
        dpg.add_theme_color(dpg.mvThemeCol_FrameBgActive, (100, 100, 100, 255))
        dpg.add_theme_color(dpg.mvThemeCol_CheckMark, (80, 200, 120, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Separator, (128, 128, 128, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Border, (110, 110, 110, 255))
        dpg.add_theme_color(dpg.mvThemeCol_BorderShadow, (0, 0, 0, 0))
        dpg.add_theme_color(dpg.mvThemeCol_TitleBg, (48, 48, 48, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TitleBgActive, (64, 64, 64, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TitleBgCollapsed, (32, 32, 32, 255))

with dpg.theme() as diamond_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (64, 224, 208, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (72, 240, 220, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (56, 200, 190, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (0, 0, 0, 255))
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 8)
        dpg.add_theme_style(dpg.mvStyleVar_FramePadding, 10, 8)

with dpg.theme() as redstone_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (200, 50, 50, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (220, 70, 70, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (180, 40, 40, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 255, 255))
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 6)

with dpg.theme() as gold_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (255, 215, 0, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (255, 235, 50, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (230, 190, 0, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (0, 0, 0, 255))
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 4)

with dpg.theme() as title_theme:
    with dpg.theme_component(dpg.mvText):
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 85, 255))

dpg.create_viewport(title="rabbits foot", width=600, height=500)
dpg.set_viewport_resizable(False)
dpg.setup_dearpygui()
dpg.bind_theme(minecraft_theme)
dpg.bind_font(default_font)

with dpg.window(pos=(0, 0), width=600, height=500, no_move=True, no_resize=True, no_collapse=True, no_title_bar=True):
    dpg.add_spacer(height=10)
    dpg.add_text("A clicker for games", tag="title_text")
    dpg.bind_item_theme("title_text", title_theme)

    dpg.add_spacer(height=10)
    dpg.add_text("Click Mode", color=(200, 200, 255, 255))
    dpg.add_radio_button(items=["toggle", "hold"], default_value="toggle", tag="selected_radio")

    dpg.add_spacer(height=10)
    dpg.add_separator()
    dpg.add_spacer(height=10)

    pop_button = dpg.add_button(label="Change Hotkey", width=160, height=35)
    dpg.bind_item_theme(pop_button, redstone_button_theme)

    dpg.add_spacer(height=10)
    dpg.add_text("CPS (Clicks Per Second)", color=(255, 200, 100, 255))
    dpg.add_input_int(default_value=start_cps, width=120, callback=no_cps, tag="custom_cps")

    keyboard.on_press_key(selected_hotkey["key"], lambda _: toggle_click())

    with dpg.popup(parent=pop_button, mousebutton=dpg.mvMouseButton_Left, tag="popup_id"):
        dpg.add_text("Press any button after start", color=(255, 255, 150, 255))
        dpg.add_text("Press any key to set hotkey", tag="hotkey_text", color=(150, 255, 150, 255))
        start_listen_btn = dpg.add_button(label="START", width=100)
        dpg.bind_item_theme(start_listen_btn, gold_button_theme)
        dpg.set_item_callback(start_listen_btn, hotkey_listen)
        close_btn = dpg.add_button(label="Close", width=100)
        dpg.bind_item_theme(close_btn, gold_button_theme)
        dpg.set_item_callback(close_btn, lambda: dpg.configure_item("popup_id", show=False))

    dpg.add_spacer(height=20)
    start_button = dpg.add_button(label="Press K to Start!", callback=toggle_click, tag="start_button", width=350, height=60)
    dpg.bind_item_theme(start_button, diamond_button_theme)

dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
