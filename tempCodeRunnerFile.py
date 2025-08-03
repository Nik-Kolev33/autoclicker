import mouse
import time
import keyboard
import threading
import dearpygui.dearpygui as dpg


selected_hotkey = {"key": "k"} #
start_cps = 10 # startup cps
clicking = False
hold_listener = False

#main func for program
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
                                while clicking and  keyboard.is_pressed(key):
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


#no negative char cps
def no_cps(sender, data):
    if data <= 0:   
        dpg.set_value(sender, 1)
    elif data > 100:
        dpg.set_value(sender, 100)

        
def hotkey_listen():
    def listen():
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN:
            selected_hotkey["key"] = event.name
            dpg.set_value("hotkey_text", f"hotkey set to {event.name}")
            dpg.configure_item("start_button", label=f"press {event.name} to start!")
    threading.Thread(target=listen, daemon=True).start()

dpg.create_context()# no idea what this does, also kind of a requirement to run 



def save_callback():
    return print("Save Clicked")



# font - reduced size for better fit
with dpg.font_registry():
    default_font = dpg.add_font("C:/Users/Enterprise/Desktop/jutoclicker/Minecraftia.ttf", 24)

# Minecraft-themed colors
with dpg.theme() as minecraft_theme:
    with dpg.theme_component(dpg.mvAll):
        # Background colors (dark stone/dirt theme)
        dpg.add_theme_color(dpg.mvThemeCol_WindowBg, (64, 64, 64, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ChildBg, (48, 48, 48, 255))
        dpg.add_theme_color(dpg.mvThemeCol_PopupBg, (32, 32, 32, 240))
        
        # Text colors (bright white/yellow like Minecraft UI)
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 255, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TextDisabled, (128, 128, 128, 255))
        
        # Button colors (stone/cobblestone theme)
        dpg.add_theme_color(dpg.mvThemeCol_Button, (85, 85, 85, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (100, 100, 100, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (120, 120, 120, 255))
        
        # Frame colors (for inputs and radio buttons)
        dpg.add_theme_color(dpg.mvThemeCol_FrameBg, (70, 70, 70, 255))
        dpg.add_theme_color(dpg.mvThemeCol_FrameBgHovered, (85, 85, 85, 255))
        dpg.add_theme_color(dpg.mvThemeCol_FrameBgActive, (100, 100, 100, 255))
        
        # Check mark color (emerald green like Minecraft emeralds)
        dpg.add_theme_color(dpg.mvThemeCol_CheckMark, (80, 200, 120, 255))
        
        # Separator color
        dpg.add_theme_color(dpg.mvThemeCol_Separator, (128, 128, 128, 255))
        
        # Border colors
        dpg.add_theme_color(dpg.mvThemeCol_Border, (110, 110, 110, 255))
        dpg.add_theme_color(dpg.mvThemeCol_BorderShadow, (0, 0, 0, 0))
        
        # Title bar colors
        dpg.add_theme_color(dpg.mvThemeCol_TitleBg, (48, 48, 48, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TitleBgActive, (64, 64, 64, 255))
        dpg.add_theme_color(dpg.mvThemeCol_TitleBgCollapsed, (32, 32, 32, 255))

# Special theme for the main start button (diamond/enchanted theme)
with dpg.theme() as diamond_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (64, 224, 208, 255))  # Turquoise/diamond color
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (72, 240, 220, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (56, 200, 190, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (0, 0, 0, 255))  # Black text for contrast
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 8)
        dpg.add_theme_style(dpg.mvStyleVar_FramePadding, 10, 8)

# Special theme for hotkey button (redstone theme)
with dpg.theme() as redstone_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (200, 50, 50, 255))  # Redstone red
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (220, 70, 70, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (180, 40, 40, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 255, 255))
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 6)

# Special theme for popup buttons (gold theme)
with dpg.theme() as gold_button_theme:
    with dpg.theme_component(dpg.mvButton):
        dpg.add_theme_color(dpg.mvThemeCol_Button, (255, 215, 0, 255))  # Gold color
        dpg.add_theme_color(dpg.mvThemeCol_ButtonHovered, (255, 235, 50, 255))
        dpg.add_theme_color(dpg.mvThemeCol_ButtonActive, (230, 190, 0, 255))
        dpg.add_theme_color(dpg.mvThemeCol_Text, (0, 0, 0, 255))  # Black text
        dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 4)

# Special theme for title text (enchanted/glowing effect)
with dpg.theme() as title_theme:
    with dpg.theme_component(dpg.mvText):
        dpg.add_theme_color(dpg.mvThemeCol_Text, (255, 255, 85, 255))  # Bright yellow

# req to run - made smaller and more compact
dpg.create_viewport(title="rabbits foot", width=600, height=500)
dpg.set_viewport_resizable(False)
dpg.setup_dearpygui()

# Apply the main theme
dpg.bind_theme(minecraft_theme)
dpg.bind_font(default_font)

# main window - removed title bar and close button
with dpg.window(width=dpg.get_viewport_width(), height=dpg.get_viewport_height(),
                no_move=True, no_resize=True, no_collapse=True, no_title_bar=True):
    
    # Center all content using groups and spacing - adjusted for proper proportions
    dpg.add_spacer(height=40)  # Top spacing (8% of height)
    
    # Center the title
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=150)  # 25% of width for centering
        title_text = dpg.add_text("A clicker for games")
        dpg.bind_item_theme(title_text, title_theme)
    
    dpg.add_spacer(height=30)  # 6% of height
    
    # Center the click mode section
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=220)  # Center the radio buttons
        with dpg.group():
            dpg.add_text("⚔ Click Mode ⚔", color=(200, 200, 255, 255))
            dpg.add_spacer(height=8)
            dpg.add_radio_button(items=["toggle", "hold"], default_value="toggle", tag="selected_radio")

    dpg.add_spacer(height=25)  # 5% of height
    
    # Center separator
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=75)  # 12.5% margin on each side
        dpg.add_separator()
        
    dpg.add_spacer(height=25)  # 5% of height
    
    # Center the hotkey button
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=220)  # Center the button
        pop_button = dpg.add_button(label="🔧 Change Hotkey", width=160, height=35)
        dpg.bind_item_theme(pop_button, redstone_button_theme)
    
    dpg.add_spacer(height=30)  # 6% of height
    
    # Center the CPS section
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=100)  # Center the CPS section
        with dpg.group():
            dpg.add_text("⚡ CPS ( Clicks Per Second ) ⚡", color=(255, 200, 100, 255))
            dpg.add_spacer(height=10)
            with dpg.group(horizontal=True):
                dpg.add_spacer(width=150)  # Center the input
                dpg.add_input_int(default_value=start_cps, width=120, callback=no_cps, tag="custom_cps")
    
    keyboard.on_press_key(selected_hotkey["key"], lambda _: toggle_click())

    with dpg.popup(parent=pop_button, mousebutton=dpg.mvMouseButton_Left, tag="popup_id"):
        dpg.add_text("🎯 Press any button after start", color=(255, 255, 150, 255))
        dpg.add_text("Press any key to set hotkey", tag="hotkey_text", color=(150, 255, 150, 255))
        
        start_listen_btn = dpg.add_button(label="⭐ START", width=100)
        dpg.bind_item_theme(start_listen_btn, gold_button_theme)
        dpg.set_item_callback(start_listen_btn, hotkey_listen)
        
        close_btn = dpg.add_button(label="❌ Close", width=100)
        dpg.bind_item_theme(close_btn, gold_button_theme)
        dpg.set_item_callback(close_btn, lambda: dpg.configure_item("popup_id", show=False))

    dpg.add_spacer(height=40)  # 8% of height
    
    # Center the main start button
    with dpg.group(horizontal=True):
        dpg.add_spacer(width=125)  # Center the button (about 20% margin)
        start_button = dpg.add_button(label="💎 Press K to Start! 💎", callback=toggle_click, tag="start_button", width=350, height=60)
        dpg.bind_item_theme(start_button, diamond_button_theme)

dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
