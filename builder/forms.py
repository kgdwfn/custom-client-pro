from django import forms
from PIL import Image


class GenerateForm(forms.Form):
    # 平台
    platform = forms.ChoiceField(
        choices=[
            ('windows', 'Windows 64位'),
            ('windows-x86', 'Windows 32位'),
            ('linux', 'Linux'),
            ('android', 'Android'),
            ('macos', 'macOS')
        ],
        initial='windows',
        label="目标平台"
    )
    
    version = forms.ChoiceField(
        choices=[
            ('master', '开发版（每夜构建）'),
            ('1.4.5', '1.4.5'),
            ('1.4.4', '1.4.4'),
            ('1.4.3', '1.4.3'),
            ('1.4.2', '1.4.2'),
            ('1.4.1', '1.4.1'),
            ('1.4.0', '1.4.0'),
            ('1.3.9', '1.3.9'),
            ('1.3.8', '1.3.8'),
            ('1.3.7', '1.3.7'),
            ('1.3.6', '1.3.6'),
            ('1.3.5', '1.3.5'),
            ('1.3.4', '1.3.4'),
            ('1.3.3', '1.3.3')
        ],
        initial='1.4.5',
        label="版本"
    )
    help_text = "“开发版”是包含最新功能的每夜构建版本，但可能稳定性较低"

    delayFix = forms.BooleanField(initial=True, required=False, label="启用延迟修复")

    # 基本设置
    exename = forms.CharField(label="EXE 文件名称", required=True)
    appname = forms.CharField(label="自定义应用名称", required=False)
    
    direction = forms.ChoiceField(
        widget=forms.RadioSelect,
        choices=[
            ('incoming', '仅允许传入连接'),
            ('outgoing', '仅允许传出连接'),
            ('both', '双向连接')
        ],
        initial='incoming',
        label="连接方向"
    )
    
    installation = forms.ChoiceField(
        label="禁用安装功能",
        choices=[
            ('installationY', '否，启用安装'),
            ('installationN', '是，禁用安装')
        ],
        initial='installationY'
    )
    
    settings = forms.ChoiceField(
        label="禁用设置界面",
        choices=[
            ('settingsY', '否，启用设置'),
            ('settingsN', '是，禁用设置')
        ],
        initial='settingsY'
    )

    # 自定义服务器
    serverIP = forms.CharField(label="主机地址（Host）", required=False)
    apiServer = forms.CharField(label="API 服务器地址", required=False)
    key = forms.CharField(label="加密密钥（Key）", required=False)
    urlLink = forms.CharField(label="自定义链接跳转地址", required=False)
    downloadLink = forms.CharField(label="自定义新版本下载地址", required=False)
    compname = forms.CharField(label="公司名称", required=False)

    # 视觉主题
    iconfile = forms.FileField(
        label="自定义应用图标（PNG 格式）",
        required=False,
        widget=forms.FileInput(attrs={'accept': 'image/png'})
    )
    logofile = forms.FileField(
        label="自定义应用 Logo（PNG 格式）",
        required=False,
        widget=forms.FileInput(attrs={'accept': 'image/png'})
    )
    iconbase64 = forms.CharField(required=False)
    logobase64 = forms.CharField(required=False)
    def clean_iconfile(self):
        print("checking icon")
        image = self.cleaned_data['iconfile']
        if image:
            try:
                img = Image.open(image)
                if img.format != 'PNG':
                    raise forms.ValidationError("仅允许 PNG 图像。")
                width, height = img.size
                if width != height:
                    raise forms.ValidationError("应用图标必须为正方形。")
                return image
            except OSError:
                raise forms.ValidationError("无效的图标文件。")
            except Exception as e:
                raise forms.ValidationError(f"处理图标时出错：{e}")
    
    theme = forms.ChoiceField(
        choices=[
            ('light', '浅色主题'),
            ('dark', '深色主题'),
            ('system', '跟随系统')
        ],
        initial='system',
        label="界面主题",
        required=False
    )
    
    themeDorO = forms.ChoiceField(
        choices=[
            ('default', '默认设置'),
            ('override', '强制覆盖')
        ],
        initial='default',
        label="主题策略",
        required=False
    )
    image_quality = forms.ChoiceField(
        choices=[
            ('best', ' 最佳'),
            ('balanced', '平衡'),
            ('low', '低'),
            ('custom', '自定义'),
        ],
        initial='balanced',
        label="图像质量",
        widget=forms.Select(attrs={'id': 'id_image_quality'})
    )
    
    custom_fps = forms.ChoiceField(
        choices=[
            (30, '30 FPS'),
            (60, '60 FPS'),
            (90, '90 FPS'),
            (120, '120 FPS'),
        ],
        initial=30,
        label="自定义帧率",
        widget=forms.Select(attrs={'id': 'id_custom_fps'})
    )

    
    # 安全设置
    passApproveMode = forms.ChoiceField(
        choices=[
            ('password', '通过密码接受会话'),
            ('click', '通过点击接受会话'),
            ('password-click', '两者均可')
        ],
        initial='password-click',
        label="会话验证方式"

    )
    
    permanentPassword = forms.CharField(
        widget=forms.PasswordInput(),
        required=False,
        label="永久密码"
    )
    


    # 权限控制
    permissionsDorO = forms.ChoiceField(
        choices=[
            ('default', '默认权限'),
            ('override', '强制覆盖权限')
        ],
        initial='default',
        label="权限策略",
        required=False
    )

    permissionsType = forms.ChoiceField(
        choices=[
            ('custom', '自定义'),
            ('full', '完全访问'),
            ('view', '仅共享屏幕')
        ],
        initial='custom',
        label="权限预设",
        required=False
    )
    # 权限控制
    enableKeyboard = forms.BooleanField(initial=True, required=False, label="启用键盘控制")
    enableClipboard = forms.BooleanField(initial=True, required=False, label="启用剪贴板同步")
    enableFileTransfer = forms.BooleanField(initial=True, required=False, label="启用文件传输")
    enableAudio = forms.BooleanField(initial=False, required=False, label="启用音频传输")
    enableTCP = forms.BooleanField(initial=True, required=False, label="启用 TCP 隧道")
    enableRemoteRestart = forms.BooleanField(initial=True, required=False, label="启用远程重启")
    enableRecording = forms.BooleanField(initial=True, required=False, label="启用会话录制")
    enableBlockingInput = forms.BooleanField(initial=True, required=False, label="启用输入锁定")
    enableRemoteModi = forms.BooleanField(initial=False, required=False, label="允许远程修改配置")
    hidecm = forms.BooleanField(initial=False, required=False, label="隐藏连接管理窗口")
    enablePrinter = forms.BooleanField(initial=False, required=False, label="启用远程打印")
    enableCamera = forms.BooleanField(initial=True, required=False, label="启用摄像头访问")
    enableTerminal = forms.BooleanField(initial=True, required=False, label="启用终端访问")
    # 安全设置
    denyLan = forms.BooleanField(initial=True, required=False, label="禁止局域网发现")
    enableDirectIP = forms.BooleanField(initial=True, required=False, label="启用直连 IP")
    autoClose = forms.BooleanField(initial=True, required=False, label="会话结束后自动关闭")
    hideSecuritySettings = forms.BooleanField(initial=False, required=False, label="隐藏安全设置")
    hideNetworkSettings = forms.BooleanField(initial=False, required=False, label="隐藏网络设置")
    hideServerSettings = forms.BooleanField(initial=False, required=False, label="隐藏服务器设置")
    hideRemotePrinterSettings = forms.BooleanField(initial=False, required=False, label="隐藏远程打印设置")

    
    defaultManual = forms.CharField(
        widget=forms.Textarea(attrs={
           'class': 'form-control auto-resize bg-dark text-light border-secondary',
           'rows': '3',
        }),
        required=False,
        label="默认设置（每行格式：key=value）"
    )

    overrideManual = forms.CharField(
        widget=forms.Textarea(attrs={
           'class': 'form-control auto-resize bg-dark text-light border-secondary',
           'rows': '3',
        }),
        required=False,
        label="强制覆盖设置（每行格式：key=value）"
    )

    # 自定义增强功能
    hideTray = forms.BooleanField(initial=False, required=False, label="隐藏系统托盘图标")
    cycleMonitor = forms.BooleanField(initial=False, required=False, label="会话顶部添加显示器切换按钮")
    xOffline = forms.BooleanField(initial=False, required=False, label="在地址簿添加离线标记")
    removeNewVersionNotif = forms.BooleanField(initial=True, required=False, label="移除官方新版本通知")
    hidePassword = forms.BooleanField(initial=False,required=False,label="移除密码显示框")
    hideMenuBar = forms.BooleanField(initial=False,required=False,label="移除设置菜单")
    removeTopNotice = forms.BooleanField(initial=True,required=False,label="移除预设密码警告")
    hideQuit = forms.BooleanField(initial=False,required=False,label="移除退出按钮")
    addcopy = forms.BooleanField(initial=False,required=False,label="添加复制按钮")
    applyprivacy = forms.BooleanField(initial=False,required=False,label="禁止退出隐私模式")
    hide_chat_voice = forms.BooleanField(initial=False,required=False,label="移除会话工具栏聊天功能")
    supercm = forms.BooleanField(initial=False,required=False,label="超级隐藏连接管理窗口")
    passpolicy = forms.BooleanField(initial=False,required=False,label="启用弱密码策略")
    no_uninstall = forms.BooleanField(initial=False,required=False,label="移除卸载功能")
    disable_install = forms.BooleanField(initial=False,required=False,label="制作便携版")
    allowD3dRender = forms.BooleanField(initial=False, required=False, label="使用 Direct3D 渲染")
    allowHostnameAsId = forms.BooleanField(initial=False, required=False, label="使用主机名作为 ID(Win10及以上系统)")
    viewOnly = forms.BooleanField(initial=False, required=False, label="仅查看模式")
    use_texture_render = forms.BooleanField(initial=False, required=False, label="使用纹理渲染(Win10及以上系统)")
    collapse_toolbar = forms.BooleanField(initial=False, required=False, label="启动会话时折叠工具栏")
    privacy_mode = forms.BooleanField(initial=False, required=False, label="默认隐私模式")
    pre_elevate_service = forms.BooleanField(initial=False, required=False, label="自动提升权限")
    hide_username_on_card = forms.BooleanField(initial=False, required=False, label="在连接卡片上隐藏用户名")
    sync_init_clipboard = forms.BooleanField(initial=False, required=False, label="同步初始剪贴板内容")
    hideProxySettings = forms.BooleanField(required=False, label="隐藏代理设置")
    hideWebsocketSettings = forms.BooleanField(required=False, label="隐藏 WebSocket 设置")
    removeWallpaper = forms.BooleanField(initial=False, required=False, label="移除桌面壁纸")



