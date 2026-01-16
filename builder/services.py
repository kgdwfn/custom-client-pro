import re
import json
import uuid
import base64
import logging
from .image import process_uploaded_image, resize_icon_to_1024, save_png, base64_to_content_file
from .encryption import encrypt_sensitive_payload
from .actions import trigger_github_workflow, create_github_run

logger = logging.getLogger(__name__)

def handle_generator_request(cleaned_data):
    platform = cleaned_data.get('platform', 'windows')
    version = cleaned_data.get('version', '1.4.4')
   #服务器配置
    server = cleaned_data.get('serverIP') or 'rs-ny.rustdesk.com'
    key = cleaned_data.get('key') or 'OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw='
    apiServer = cleaned_data.get('apiServer') or (server + ":21114")
    urlLink = cleaned_data.get('urlLink') or "https://lndesk.com"
    downloadLink = cleaned_data.get('downloadLink') or "https://lndesk.com/download"
    #通用设置
    appname = cleaned_data.get('appname', '')
    filename = cleaned_data.get('exename', '')
    compname = (cleaned_data.get('compname') or "Purslane Ltd").replace("&", "\\&")
    direction = cleaned_data.get('direction', 'both')
    installation = cleaned_data.get('installation', 'installationY')
    settings = cleaned_data.get('settings', 'settingsY')
    #外观设置
    theme = cleaned_data.get('theme', 'system')
    themeDorO = cleaned_data.get('themeDorO', 'default')
    image_quality = cleaned_data.get('image_quality', 'balanced')
    custom_fps = cleaned_data.get('custom_fps', 30)
    # 安全设置
    passApproveMode = cleaned_data.get('passApproveMode', 'password-click')
    permPass = cleaned_data.get('permanentPassword', '')
    denyLan = cleaned_data.get('denyLan', False)
    enableDirectIP = cleaned_data.get('enableDirectIP', False)
    autoClose = cleaned_data.get('autoClose', True)
    hideSecuritySettings = cleaned_data.get('hideSecuritySettings', False)
    hideNetworkSettings = cleaned_data.get('hideNetworkSettings', False)
    hideServerSettings = cleaned_data.get('hideServerSettings', False)
    hideRemotePrinterSettings = cleaned_data.get('hideRemotePrinterSettings', False)
    passpolicy = cleaned_data.get('passpolicy', False)
    removeTopNotice = cleaned_data.get('removeTopNotice', False)
    hidecm = cleaned_data.get('hidecm', False)
    hideProxySettings = cleaned_data.get('hideProxySettings', False)
    hideWebsocketSettings = cleaned_data.get('hideWebsocketSettings', False)
    #附加功能
    delayFix = cleaned_data.get('delayFix', False)
    cycleMonitor = cleaned_data.get('cycleMonitor', False)
    xOffline = cleaned_data.get('xOffline', False)
    removeNewVersionNotif = cleaned_data.get('removeNewVersionNotif', False)
    hidePassword = cleaned_data.get('hidePassword', False)
    hideMenuBar = cleaned_data.get('hideMenuBar', False)
    hideQuit = cleaned_data.get('hideQuit', False)
    addcopy = cleaned_data.get('addcopy', False)
    applyprivacy = cleaned_data.get('applyprivacy', False)
    supercm  = cleaned_data.get('supercm', False)
    hide_chat_voice = cleaned_data.get('hide_chat_voice', False)
    no_uninstall = cleaned_data.get('no_uninstall', False)
    disable_install = cleaned_data.get('disable_install', False)
    hideTray = cleaned_data.get('hideTray', False)
    allowD3dRender = cleaned_data.get('allowD3dRender', True)
    allowHostnameAsId = cleaned_data.get('allowHostnameAsId', False)
    viewOnly = cleaned_data.get('viewOnly', False)
    use_texture_render = cleaned_data.get('use_texture_render', False)
    collapse_toolbar = cleaned_data.get('collapse_toolbar', False)
    privacy_mode = cleaned_data.get('privacy_mode', False)
    pre_elevate_service = cleaned_data.get('pre_elevate_service', False)
    hide_username_on_card = cleaned_data.get('hide_username_on_card', False)
    sync_init_clipboard = cleaned_data.get('sync_init_clipboard', False)
    # 权限控制
    permissionsType = cleaned_data.get('permissionsType', 'custom')
    enableKeyboard = cleaned_data.get('enableKeyboard', True)
    enableClipboard = cleaned_data.get('enableClipboard', True)
    enableFileTransfer = cleaned_data.get('enableFileTransfer', True)
    enableAudio = cleaned_data.get('enableAudio', False)
    enableTCP = cleaned_data.get('enableTCP', True)
    enableRemoteRestart = cleaned_data.get('enableRemoteRestart', True)
    enableRecording = cleaned_data.get('enableRecording', True)
    enableBlockingInput = cleaned_data.get('enableBlockingInput', True)
    enableRemoteModi = cleaned_data.get('enableRemoteModi', False)
    enablePrinter = cleaned_data.get('enablePrinter', False)
    enableCamera = cleaned_data.get('enableCamera', True)
    enableTerminal = cleaned_data.get('enableTerminal', True)
    #其他高级设置
    removeWallpaper = cleaned_data.get('removeWallpaper', False)
    defaultManual = cleaned_data.get('defaultManual', '')
    overrideManual = cleaned_data.get('overrideManual', '')

    if all(char.isascii() for char in filename):
        filename = re.sub(r'[^\w\s-]', '_', filename).strip().replace(" ", "_")
    else:
        filename = "rustdesk"
    if not all(char.isascii() for char in appname):
        appname = "rustdesk"
    if disable_install:
       pre_elevate_service =True
    if installation:
       pre_elevate_service =True

    myuuid = str(uuid.uuid4())

    iconlink = False
    logolink = False

    try:
        iconfile = cleaned_data.get('iconfile') or cleaned_data.get('iconbase64')
        if iconfile:
            if isinstance(iconfile, str) and iconfile.startswith('data:image/png;base64,'):
                iconfile = base64_to_content_file(iconfile, "icon.png")
            if hasattr(iconfile, 'chunks') or hasattr(iconfile, 'read'):
                processed_icon = resize_icon_to_1024(iconfile)
                if save_png(processed_icon, uuid_str=myuuid, name="icon.png"):
                    iconlink = True
    except Exception as e:
        logger.warning(f"Failed to process icon: {str(e)}")

    try:
        logofile = cleaned_data.get('logofile') or cleaned_data.get('logobase64')
        if logofile:
            if isinstance(logofile, str) and logofile.startswith('data:image/png;base64,'):
                logofile = base64_to_content_file(logofile, "logo.png")
            if hasattr(logofile, 'chunks') or hasattr(logofile, 'read'):
                processed_logo = resize_icon_to_1024(logofile)
                if save_png(processed_logo, uuid_str=myuuid, name="logo.png"):
                    logolink = True
    except Exception as e:
        logger.warning(f"Failed to process logo: {str(e)}")

    decodedCustom = {}
    decodedCustom['conn-type'] = direction
    if installation == "installationN":
        decodedCustom['disable-installation'] = 'Y'
    if settings == "settingsN":
        decodedCustom['disable-settings'] = 'Y'
    if appname.upper() != "rustdesk".upper() and appname != "":
        decodedCustom['app-name'] = appname
    decodedCustom['override-settings'] = {}
    decodedCustom['default-settings'] = {}
    if permPass != "":
        decodedCustom['password'] = permPass

    if theme != "system":
        target_dict = decodedCustom['default-settings'] if themeDorO == "default" else decodedCustom['override-settings']
        if platform == "windows-x86":
            target_dict['allow-darktheme'] = 'Y' if theme == "dark" else 'N'
        else:
            target_dict['theme'] = theme

    decodedCustom['enable-lan-discovery'] = 'N' if denyLan else 'Y'
    decodedCustom['allow-auto-disconnect'] = 'Y' if autoClose else 'N'
    
    if direction == "incoming":
        viewOnly = False 
        cycleMonitor = False
        xOffline = False
        hide_chat_voice = False
        privacy_mode =  False
        
    if direction == "outgoing":
       no_uninstall =False
    if int(custom_fps) > 30:
        image_quality = 'custom'
    decodedCustom.update({
        'image-quality': image_quality,
        'custom-fps': str(custom_fps),
    })
    
    decodedCustom['view-only'] = 'Y' if viewOnly else 'N'
    
    default_settings = decodedCustom.get('default-settings', {})
    override_settings = decodedCustom.get('override-settings', {})

    FIELD_TO_SECTION = {
        # --- default ---
        'access-mode': 'default',
        'verification-method': 'default',
        'approve-mode': 'default',
        'enable-keyboard': 'default',
        'enable-clipboard': 'default',
        'enable-file-transfer': 'default',
        'enable-audio': 'default',
        'enable-tunnel': 'default',
        'enable-remote-restart': 'default',
        'enable-record-session': 'default',
        'enable-block-input': 'default',
        'allow-remote-config-modification': 'default',
        'direct-server': 'default',
        'enable-remote-printer': 'default',
        'enable-camera': 'default',
        'enable-terminal': 'default',
        'allow-remove-wallpaper': 'default',
        'allow-d3d-render': 'default',
        'allow-hostname-as-id': 'default',
        'enable-abr': 'default',
        'enable-hwcodec': 'default',
        'use-texture-render': 'default',
        'collapse-toolbar': 'default',
        'privacy-mode': 'default',
        'pre-elevate-service': 'default',
        'hide-username-on-card': 'default',
        'sync-init-clipboard': 'default',
         # --- override ---
        'allow-hide-cm': 'override',
        'hide-tray': 'override',
        'hide-security-settings': 'override',
        'hide-network-settings': 'override',
        'hide-server-settings': 'override',
        'hide-remote-printer-settings': 'override',
        'hide-proxy-settings': 'override',
        'hide-websocket-settings': 'override',
    }
    
    if supercm or hidecm:
       supercm = True
       hidecm = True
       passApproveMode = 'passwords'
       verification_method = 'use-both-passwords'
    else:
       verification_method = 'use-both-passwords'
   
    config_items = {
        'access-mode': permissionsType,
        'enable-keyboard': 'Y' if enableKeyboard else 'N',
        'enable-clipboard': 'Y' if enableClipboard else 'N',
        'enable-file-transfer': 'Y' if enableFileTransfer else 'N',
        'enable-audio': 'Y' if enableAudio else 'N',
        'enable-tunnel': 'Y' if enableTCP else 'N',
        'enable-remote-restart': 'Y' if enableRemoteRestart else 'N',
        'enable-record-session': 'Y' if enableRecording else 'N',
        'enable-block-input': 'Y' if enableBlockingInput else 'N',
        'allow-remote-config-modification': 'Y' if enableRemoteModi else 'N',
        'direct-server': 'Y' if enableDirectIP else 'N',
        'verification-method': verification_method, 
        'approve-mode': passApproveMode,
        'allow-hide-cm': 'Y' if hidecm else 'N',
        'allow-remove-wallpaper': 'Y' if removeWallpaper else 'N',
        'enable-remote-printer': 'Y' if enablePrinter else 'N',
        'enable-camera': 'Y' if enableCamera else 'N',
        'enable-terminal': 'Y' if enableTerminal else 'N',
        'hide-security-settings': 'Y' if hideSecuritySettings else 'N',
        'hide-network-settings': 'Y' if hideNetworkSettings else 'N',
        'hide-server-settings': 'Y' if hideServerSettings else 'N',
        'hide-remote-printer-settings': 'Y' if hideRemotePrinterSettings else 'N',
        'hide-proxy-settings': 'Y' if hideProxySettings else 'N',
        'hide-websocket-settings': 'Y' if hideWebsocketSettings else 'N',
        'hide-tray': 'Y' if hideTray else 'N',
        'allow-d3d-render': 'Y' if allowD3dRender else 'N',
        'allow-hostname-as-id': 'Y' if allowHostnameAsId else 'N',
        'use-texture-render': 'Y' if use_texture_render else 'N',
        'collapse-toolbar': 'Y' if collapse_toolbar else 'N',
        'privacy-mode': 'Y' if privacy_mode else 'N',
        'pre-elevate-service': 'Y' if pre_elevate_service else 'N',
        'hide-username-on-card': 'Y' if hide_username_on_card else 'N',
        'sync-init-clipboard': 'Y' if sync_init_clipboard else 'N',
    }  
    for key, value in config_items.items():
        section = FIELD_TO_SECTION.get(key, 'default')
        if section == 'default':
           default_settings[key] = value
        elif section == 'override':
            override_settings[key] = value
    decodedCustom['default-settings'] = default_settings
    decodedCustom['override-settings'] = override_settings
    decodedCustomJson = json.dumps(decodedCustom)
    encodedCustom = base64.b64encode(decodedCustomJson.encode("ascii")).decode("ascii")
    extras = {
        'urlLink': urlLink,
        'downloadLink': downloadLink,
        'delayFix': 'true' if delayFix else 'false',
        'version': version,
        'gdpro': 'true',
        'cycleMonitor': 'true' if cycleMonitor else 'false',
        'xOffline': 'true' if xOffline else 'false',
        'removeNewVersionNotif': 'true' if removeNewVersionNotif else 'false',
        'hidePassword': 'true' if hidePassword else 'false',
        'hideMenuBar': 'true' if hideMenuBar else 'false',
        'removeTopNotice': 'true' if removeTopNotice else 'false',
        'hideQuit': 'true' if hideQuit else 'false',
        'addcopy': 'true' if addcopy else 'false',
        'applyprivacy': 'true' if applyprivacy else 'false',
        'hide_chat_voice': 'true' if hide_chat_voice else 'false',
        'supercm': 'true' if supercm  else 'false',
        'passpolicy': 'true' if passpolicy else 'false',
        'no_uninstall': 'true' if no_uninstall else 'false',
        'disable_install': 'true' if disable_install else 'false',
        'compname': compname,
    }

    extra_input = json.dumps(extras)

    logger.info(f"Preparing to encrypt sensitive payload for UUID: {myuuid}")
    try:
        sensitive_payload = {"server": server, "key": key, "apiServer": apiServer}
        serverinfo = encrypt_sensitive_payload(sensitive_payload)
        logger.info(f"Encrypted core length: {len(serverinfo)} chars")
    except Exception as e:
        logger.exception("Encryption failed")
        raise

    try:
        trigger_github_workflow(
            myuuid=myuuid,
            filename=filename,
            platform=platform,
            serverinfo=serverinfo,
            encodedCustom=encodedCustom,
            logolink=logolink,
            iconlink=iconlink,
            appname=appname,
            extra_input=extra_input
        )
        logger.info("GitHub workflow triggered successfully!")
        create_github_run(myuuid, filename=filename, direction=direction)
        return {
            'filename': filename,
            'uuid': myuuid,
            'status': "",
            'platform': platform
        }
    except Exception as e:
        logger.exception("Failed to trigger build via actions.py")
        raise
