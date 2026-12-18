import tkinter as tk
from PIL import Image,ImageTk
from tkinter import ttk
from tkinter import StringVar
from tkinter import messagebox
import random
import winsound
import os
import sys
import zcxmk

class game_main:
    def __init__(self,root):
        # 主窗口属性
        self.root_x = 400  # 主窗口大小x
        self.root_y = 500  # 主窗口大小y
        self.root_start_site_1 = 200  # 初始位置1
        self.root_start_site_2 = 200  # 初始位置2

        if getattr(sys, 'frozen', False):
            # 打包成exe时，取exe所在目录
            self.base_path = os.path.dirname(sys.executable)
        else:
            # 直接运行py文件时，取py文件所在目录
            self.base_path = os.path.dirname(os.path.abspath(__file__))
        self.sound_path = os.path.join(self.base_path, "bcmyx1.wav")
        self.sound_path2 = os.path.join(self.base_path, "bcmyx2bj.wav")

        """数据分析"""
        self.Aalldamage = 0  #主伤害
        self.Aalllifesteal = 0  #总吸血
        self.Aall42damage = 0  #总末世
        self.Aall45damage = 0  #总宗师
        self.Aall59damage = 0  #总红莲
        self.Aall60damage = 0  #总血手
        self.Aall61damage = 0  #总烈火

        self.Aall63damage = 0  #总破盾
        self.Aall64damage = 0  #总野区精灵
        self.Aall79damage = 0  #总回响之杖

        self.Aall2damage = 0  #总马超
        self.Aall6damage = 0  #总鲁班
        self.Aall8damage = 0  #总马可
        self.Aall15damage = 0  #总诸葛
        self.Aall21damage = 0  #总虞姬
        self.Aall23damage = 0  #总百里
        self.Aall24damage = 0  #总公孙离
        self.Aall25damage = 0  #总达摩
        self.Aall27damage = 0  #总老虎
        self.Aall28damage = 0  #总橘子

        self.Aall31damage = 0  #总玄策

        self.Aall35damage = 0  #总反甲

        self.Aall43damage = 0  #总霸者
        self.Aall55damage = 0  #总绝望
        self.Aall57damage = 0  #总守卫之灵
        self.Aall66damage = 0  #总护手
        self.Aall81damage = 0  #总回血之心

        self.Balldamage = 0  # 主伤害
        self.Balllifesteal = 0  # 总吸血
        self.Ball42damage = 0  # 总末世
        self.Ball45damage = 0  # 总宗师
        self.Ball59damage = 0  # 总红莲
        self.Ball60damage = 0  # 总血手
        self.Ball61damage = 0  # 总烈火
        self.Ball63damage = 0  # 总破盾
        self.Ball64damage = 0  # 总野区精灵
        self.Ball79damage = 0  # 总回响之杖
        self.Ball2damage = 0  # 总马超
        self.Ball6damage = 0  # 总鲁班
        self.Ball8damage = 0  # 总马可
        self.Ball15damage = 0  # 总诸葛
        self.Ball21damage = 0  # 总虞姬
        self.Ball23damage = 0  # 总百里
        self.Ball24damage = 0  # 总公孙离
        self.Ball25damage = 0  # 总达摩
        self.Ball27damage = 0  # 总老虎
        self.Ball28damage = 0  # 总橘子
        self.Ball31damage = 0  # 总玄策

        self.Ball35damage = 0  # 总反甲
        self.Ball43damage = 0  # 总霸者
        self.Ball55damage = 0  # 总绝望
        self.Ball57damage = 0  # 总守卫之灵
        self.Ball66damage = 0  # 总守卫之灵
        self.Ball81damage = 0  # 总回血之心

        """A基础属性变量"""
        self.Amax_HP = 0  # 最大血量
        self.AHP = 0  # 当前血量
        self.Aphysical_attack = 0  # 物理攻击
        self.Aphysical_defense = 0  # 物理防御
        self.Acritical_rate = 0  # 暴击率
        self.Acritical_damage = 0  # 暴击效果
        self.Aphysical_penetration_percentage = 0  # 百分比物理穿透
        self.Aphysical_penetration_random_min = 0  # 最小物理穿透
        self.Aphysical_penetration_random_max = 0  # 最大物理穿透
        self.Adamage_bonus = 0  # 伤害加成
        self.Aphysical_lifesteal = 0  # 物理吸血
        self.Alifesteal_bonus = 0  # 吸血加成
        self.Amovement_speed = 0  # 移速
        self.Amovement_speed_bonus = 0  # 移速加成
        self.Adamage_reduction = 0  # 伤害减免
        self.Ashield = 0  # 护盾值
        self.Adamage_block = 0  # 伤害格挡
        self.Acritical_reduction = 0  # 暴击减伤
        self.Aheal_suppression = 0  # 抑制治疗
        self.Amovement_speed_reduction = 0  # 移速减免百分比
        self.Amovement_speed_value = 0  # 移速减免固定值
        self.Aguardian_angel = 0  #复活甲个数
        self.Asaber = 0  #名刀个数
        self.Ahero = 0  #选择的英雄
        self.Aequipment_list = [0,0,0,0,0,0]
        self.Aherocooldown = 0
        self.Askillcooldown = [0,0,0,0,0,0]
        self.Aistrue_damage = 0  #真实伤害
        self.Aissuper_armor = 0  #霸体
        #A主伤害
        self.Adamage = 0  #A的主伤害
        #A木兰
        self.A10form = 0  #木兰当前形态
        self.A10old_form = 0  #木兰旧当前形态
        self.A10light_layers = 0  #木兰轻剑被动
        self.A10heavy_layers = 0  #木兰重剑被动
        self.A10oldheavy_layers = 0  #木兰旧重剑被动
        #A吕布
        self.A9layers = 0  #吕布是否加吸血
        self.A9old_layers = 0  #吕布旧是否加吸血
        #A马可
        self.A8damage = 0  #马可增伤
        self.A8layers = 0  #马可被动层数
        #A马超
        self.A2gun = 0  #马超存的枪
        self.A2damage = 0  #马超增伤
        self.A2heal = 0  #马超回血
        #A狂铁
        self.A5layers = 0  #狂铁被动层数
        self.A5old_layers = 0  #狂铁旧被动层数
        #A鲁班
        self.A6damage = 0  #鲁班被动层数
        self.A6hit = 0  #鲁班被动命中
        #A沉默冷却
        self.Aslice = 0  #沉默冷却
        self.Aslice_movespeed = 0  #沉默原移速
        #A赵云旧血量
        self.A13oldHP = 0  #赵云旧血量
        self.A13damage_reduction = 0  # 赵云免伤
        #A蒙恬被动
        self.A14layers = 0  #蒙恬小兵
        #A诸葛被动
        self.A15layers = 0  #诸葛被动
        self.A15damage = 0  #诸葛增伤
        #A关羽被动
        self.A16true = 0  #关羽是否增加属性
        #A元歌傀儡
        self.A17people = 0  #元歌傀儡
        #A镜被动
        self.A18layers = 0  #镜被动
        #A项羽被动
        self.A19layers = 0  #项羽被动
        # A程咬金被动
        self.A20oldHP = 0  # 程咬金旧血量
        self.A20physical_attack = 0  # 程咬金攻击
        #A虞姬被动
        self.A21layers = 0  #虞姬被动
        self.A21damage = 0  # 虞姬增伤
        #A司空震被动
        self.A22layers = 0  #司空震被动
        self.A22big = 0  #司空震大招
        self.A22buff_end = -1  #司空震105%增伤到期回合
        self.A22def_drop = 0  #司空震开大降防记录
        #A百里守约被动
        self.A23layers = 0  #百里守约被动
        self.A23oldlayers = 0  # 百里守约旧被动
        self.A23damage = 0  #百里守约伤害
        #A公孙离被动
        self.A24layers = 0  #公孙离被动
        self.A24layers2 = 0  # 公孙离印记
        self.A24damage = 0  #公孙离伤害
        #A达摩被动
        self.A25layers = 0  #达摩被动
        self.A25damage = 0  #达摩伤害
        self.A25damage2 = 0  #达摩技能伤害
        #A白起被动
        self.A26layers = 0  #白起被动
        self.A26oldlayers = 0  #白起旧被动
        self.A26physical_lifesteal = 0  #白起吸血
        self.A26damage_reduction = 0  #白起免伤
        self.A26damage_block = 0  #白起格挡
        self.A26lifesteal_bonus = 0  #白起吸血加成
        #A老虎被动
        self.A27layers = 0  #老虎形态
        self.A27layers2 = 0  #老虎被动
        self.A27layers3 = 0  #老虎强化a
        self.A27damage = 0  #老虎伤害
        #A橘右京被动
        self.A28layers = 0  #橘右京被动
        self.A28damage = 0  #橘右京伤害
        #A伽罗被动
        self.A29layers = 0  #伽罗被动
        self.A29layers2 = -1  #伽罗被动
        self.A29damage = 0  #伽罗伤害
        #A百里玄策被动
        self.A31layers = 0  #百里玄策是否勾中
        self.A31layers2 = 50  #百里玄策勾中概率
        self.A31layers3 = 0  #百里玄策降低敌人移速
        self.A31layers4 = -1  #百里玄策降低敌人移速冷却
        #A杨戬被动
        self.A32layers = 0  #杨戬被动
        self.A32layers2 = -1  #杨戬是否开大
        self.A32layers3 = 0  #杨戬大招持续
        self.A32physical_attack = 0  #杨戬物理攻击
        self.A32physical_defense = 0  #杨戬物理防御
        #A耀被动
        self.A33layers = 0  #耀星削待扣
        #A反甲伤害
        self.A35damage = 0  #反甲反伤
        #A破军
        self.A38layers = 0  #破军被动
        #A爆裂之甲
        self.A40 = 0  #是否拥有爆裂之甲
        self.A40layers = 0  #爆裂之甲被动
        self.A40oldlayers = 0  #爆裂之甲被动
        self.A40damage_bonus = 0  #伤害加成
        self.A40movement_speed_bonus = 0  #移速加成
        #A末世
        self.A42 = 0  #是否拥有末世
        self.A42damage = 0  #末世伤害
        #A霸者重装
        self.A43 = 0
        #A不祥征兆
        self.A44 = 0
        self.A44layers = 0
        #A宗师之力
        self.A45 = 0
        self.A45layers = 0
        self.A45damage = 0
        #A血地攻杀
        self.A46 = 0
        self.A46oldHP = 0
        self.A46physical_attack = 0
        #A吸血值
        self.Alifesteal = 0
        #A不死鸟
        self.A49 = 0
        self.A49oldHP = 0
        self.A49lifesteal_bonus = 0
        #A苍穹
        self.A50 = 0
        self.A50layers = -1
        # A弱化
        self.A51 = 0
        self.A51layers = -1
        #A晕眩
        self.A52 = 0
        self.A52layers = -1
        self.A52movement_speed = 0
        #A极寒风暴
        self.A53 = 0
        self.A53layers = 0
        self.A53oldlayers = 0
        self.A53physical_defense = 0
        self.A53movement_speed = 0
        #A绝望护盾
        self.A55 = 0
        #A守卫之灵
        self.A57 = 0
        #A制裁之刃
        self.A58 = 0
        #A红莲斗篷
        self.A59 = 0
        self.A59damage = 0
        #A血手
        self.A60 = 0
        self.A60damage = 0
        #A烈火刃
        self.A61 = 0
        self.A61damage = 0
        self.A61hit = 0
        #A凝冰
        self.A62 = 0
        #A破盾晶石
        self.A63 = 0
        #A野区精灵
        self.A64 = 0
        self.A64damage = 0
        #A疾跑
        self.A65 = 0
        self.A65layers = -1
        #A护手
        self.A66 = 0
        self.A66oldHP = 0
        #A龙鳞甲
        self.A67 = 0
        #A反击荣耀
        self.A68 = 0
        self.A68layers = -1
        #A野刀
        self.A70 = 0
        #A因果报应
        self.A71 = 0
        #A减抗石
        self.A72 = 0
        self.A72layers = -1
        #A反噬
        self.A73 = 0
        self.A73layers = 0
        #A肉野刀
        self.A78 = 0
        #A回响被动
        self.A79 = 0
        self.A79layers = -1
        #A回血之心
        self.A81 = 0
        #A狂暴
        self.A83layers = -1
        #A碎盾皿
        self.A84 = 0
        self.A84oldshield = 0

        """B基础属性变量"""
        self.Bmax_HP = 0  # 最大血量
        self.BHP = 0  # 当前血量
        self.Bphysical_attack = 0  # 物理攻击
        self.Bphysical_defense = 0  # 物理防御
        self.Bcritical_rate = 0  # 暴击率
        self.Bcritical_damage = 0  # 暴击效果
        self.Bphysical_penetration_percentage = 0  # 百分比物理穿透
        self.Bphysical_penetration_random_min = 0  # 最小物理穿透
        self.Bphysical_penetration_random_max = 0  # 最大物理穿透
        self.Bdamage_bonus = 0  # 伤害加成
        self.Bphysical_lifesteal = 0  # 物理吸血
        self.Blifesteal_bonus = 0  # 吸血加成
        self.Bmovement_speed = 0  # 移速
        self.Bmovement_speed_bonus = 0  # 移速加成
        self.Bdamage_reduction = 0  # 伤害减免
        self.Bshield = 0  # 护盾值
        self.Bdamage_block = 0  # 伤害格挡
        self.Bcritical_reduction = 0  # 暴击减伤
        self.Bheal_suppression = 0  # 抑制治疗
        self.Bmovement_speed_reduction = 0  # 移速减免百分比
        self.Bmovement_speed_value = 0  # 移速减免固定值
        self.Bguardian_angel = 0  # 复活甲个数
        self.Bsaber = 0  # 名刀个数
        self.Bhero = 0  # 选择的英雄
        self.Bequipment_list = [0,0,0,0,0,0]
        self.Bherocooldown = 0
        self.Bskillcooldown = [0,0,0,0,0,0]
        self.Bistrue_damage = 0  # 真实伤害
        self.Bissuper_armor = 0  # 霸体
        #B主伤害
        self.Bdamage = 0  #B的主伤害
        # B木兰
        self.B10form = 0  # 木兰当前形态
        self.B10old_form = 0  #木兰旧当前形态
        self.B10light_layers = 0  # 木兰轻剑被动
        self.B10heavy_layers = 0  # 木兰重剑被动
        self.B10oldheavy_layers = 0  # 木兰旧重剑被动
        # B吕布
        self.B9layers = 0  # 吕布是否加吸血
        self.B9old_layers = 0  # 吕布旧是否加吸血
        # B马可
        self.B8damage = 0  # 马可增伤
        self.B8layers = 0  # 马可被动层数
        # B马超
        self.B2gun = 0  #马超存的枪
        self.B2damage = 0  # 马超增伤
        self.B2heal = 0  #马超回血
        # B狂铁
        self.B5layers = 0  #狂铁被动层数
        self.B5old_layers = 0  # 狂铁旧被动层数
        # B鲁班
        self.B6damage = 0  # 鲁班被动层数
        self.B6hit = 0  #鲁班被动命中
        #B沉默冷却
        self.Bslice = 0  #B沉默冷却
        self.Bslice_movespeed = 0  # 沉默原移速
        #B赵云旧血量
        self.B13oldHP = 0  # 赵云旧血量
        self.B13damage_reduction = 0  #赵云免伤
        #B蒙恬被动
        self.B14layers = 0  # 蒙恬小兵
        #B诸葛被动
        self.B15layers = 0  # 诸葛被动
        self.B15damage = 0  # 诸葛增伤
        #B关羽被动
        self.B16true = 0  # 关羽是否增加属性
        #B元歌傀儡
        self.B17people = 0  # 元歌傀儡
        # B镜被动
        self.B18layers = 0  # 镜被动
        # B项羽被动
        self.B19layers = 0  # 项羽被动
        # B程咬金被动
        self.B20oldHP = 0  # 程咬金旧血量
        self.B20physical_attack = 0  # 程咬金攻击
        # B虞姬被动
        self.B21layers = 0  # 虞姬被动
        self.B21damage = 0  #虞姬增伤
        # B司空震被动
        self.B22layers = 0  # 司空震被动
        self.B22big = 0  # 司空震大招
        self.B22buff_end = -1  # 司空震105%增伤到期回合
        self.B22def_drop = 0  # 司空震开大降防记录
        # B百里守约
        self.B23layers = 0  # 百里守约被动
        self.B23oldlayers = 0  #百里守约旧被动
        self.B23damage = 0  # 百里守约伤害
        # B公孙离被动
        self.B24layers = 0  # 公孙离被动
        self.B24layers2 = 0  #公孙离印记
        self.B24damage = 0  # 公孙离伤害
        # B达摩被动
        self.B25layers = 0  # 达摩被动
        self.B25damage = 0  #达摩伤害
        self.B25damage2 = 0  # 达摩技能伤害
        # B白起被动
        self.B26layers = 0  # 白起被动
        self.B26oldlayers = 0  # 白起旧被动
        self.B26physical_lifesteal = 0  # 白起吸血
        self.B26damage_reduction = 0  # 白起免伤
        self.B26damage_block = 0  # 白起格挡
        self.B26lifesteal_bonus = 0  # 白起吸血加成
        # B老虎被动
        self.B27layers = 0  # 老虎形态
        self.B27layers2 = 0  # 老虎被动
        self.B27layers3 = 0  # 老虎强化a
        self.B27damage = 0  # 老虎伤害
        # B橘右京被动
        self.B28layers = 0  # 橘右京被动
        self.B28damage = 0  # 橘右京伤害
        # B伽罗被动
        self.B29layers = 0  # 伽罗被动
        self.B29layers2 = -1  # 伽罗被动
        self.B29damage = 0  # 伽罗伤害
        # B百里玄策被动
        self.B31layers = 0  # 百里玄策是否勾中
        self.B31layers2 = 50  # 百里玄策勾中概率
        self.B31layers3 = 0  # 百里玄策降低敌人移速
        self.B31layers4 = -1  # 百里玄策降低敌人移速冷却
        # B杨戬被动
        self.B32layers = 0  # 杨戬被动
        self.B32layers2 = -1  # 杨戬是否开大
        self.B32layers3 = 0  # 杨戬大招持续
        self.B32physical_attack = 0  # 杨戬物理攻击
        self.B32physical_defense = 0  # 杨戬物理防御
        # B耀被动
        self.B33layers = 0  # 耀星削待扣
        # B反甲伤害
        self.B35damage = 0  # 反甲反伤
        # B破军
        self.B38layers = 0  # 破军被动
        # B爆裂之甲
        self.B40 = 0  # 是否拥有爆裂之甲
        self.B40layers = 0  # 爆裂之甲被动
        self.B40oldlayers = 0  # 爆裂之甲被动
        self.B40damage_bonus = 0  # 伤害加成
        self.B40movement_speed_bonus = 0  # 移速加成
        # B末世
        self.B42 = 0  # 是否拥有末世
        self.B42damage = 0  # 末世伤害
        # B霸者重装
        self.B43 = 0
        # B不祥征兆
        self.B44 = 0
        self.B44layers = 0
        # B宗师之力
        self.B45 = 0
        self.B45layers = 0
        self.B45damage = 0
        # B血地攻杀
        self.B46 = 0
        self.B46oldHP = 0
        self.B46physical_attack = 0
        # B吸血值
        self.Blifesteal = 0
        # B不死鸟
        self.B49 = 0
        self.B49oldHP = 0
        self.B49lifesteal_bonus = 0
        # B苍穹
        self.B50 = 0
        self.B50layers = -1
        # B弱化
        self.B51 = 0
        self.B51layers = -1
        # B晕眩
        self.B52 = 0
        self.B52layers = -1
        self.B52movement_speed = 0
        # B极寒风暴
        self.B53 = 0
        self.B53layers = 0
        self.B53oldlayers = 0
        self.B53physical_defense = 0
        self.B53movement_speed = 0
        # B绝望护盾
        self.B55 = 0
        # B守卫之灵
        self.B57 = 0
        # B制裁之刃
        self.B58 = 0
        # B红莲斗篷
        self.B59 = 0
        self.B59damage = 0
        # B血手
        self.B60 = 0
        self.B60damage = 0
        # B烈火刃
        self.B61 = 0
        self.B61damage = 0
        self.B61hit = 0
        # B凝冰
        self.B62 = 0
        # B破盾晶石
        self.B63 = 0
        # B野区精灵
        self.B64 = 0
        self.B64damage = 0
        # B疾跑
        self.B65 = 0
        self.B65layers = -1
        # B护手
        self.B66 = 0
        self.B66oldHP = 0
        # B龙鳞甲
        self.B67 = 0
        # B反击荣耀
        self.B68 = 0
        self.B68layers = -1
        # B野刀
        self.B70 = 0
        # B因果报应
        self.B71 = 0
        #B减抗石
        self.B72 = 0
        self.B72layers = -1
        # B反噬
        self.B73 = 0
        self.B73layers = 0
        # B肉野刀
        self.B78 = 0
        # B回响被动
        self.B79 = 0
        self.B79layers = -1
        # B回血之心
        self.B81 = 0
        # B狂暴
        self.B83layers = -1
        # B碎盾皿
        self.B84 = 0
        self.B84oldshield = 0

        # 游戏变量
        self.game_turn = 0
        self.battle_started = False
        self.A_cc_locked = 0
        self.A_cc_saved_speed = 0
        self.B_cc_locked = 0
        self.B_cc_saved_speed = 0

        self.root = root
        self.root.title('双人对战 1.0.2.11')
        self.root.geometry(f"{self.root_x}x{self.root_y}+{self.root_start_site_1}+{self.root_start_site_2}")
        self.root.resizable(width=False, height=False)
        root_icon = tk.PhotoImage(file=os.path.join(self.base_path, "assets", "两拳头对放图标.png"))
        self.root.iconphoto(True, root_icon)
        self.main_frame = tk.Frame(self.root, bg="#b28652", bd=3, relief="solid")
        self.main_frame.pack(fill="both", expand=True)
        # 血量标签加载
        self.alabel = tk.Label(self.main_frame, text=f"血量:{self.AHP}", bg="#000000", fg="#ff0000", width=13, height=1,font=("微软雅黑", 14, "bold"), anchor="w")
        self.alabel.place(x=10, y=10)
        self.blabel = tk.Label(self.main_frame, text=f"血量:{self.BHP}", bg="#000000", fg="#ff0000", width=13, height=1,font=("微软雅黑", 14, "bold"), anchor="w")
        self.blabel.place(x=223, y=10)
        # vs图片加载
        self.vs_img_open = Image.open(os.path.join(self.base_path, "assets", "背景透明VS处理.gif"))
        self.original_width, self.original_height = self.vs_img_open.size
        self.scale_ratio = 0.06
        self.new_width = int(round(self.original_width * self.scale_ratio))
        self.new_height = int(round(self.original_height * self.scale_ratio))
        self.vs_img_resized = self.vs_img_open.resize((self.new_width, self.new_height))
        self.vs_img = ImageTk.PhotoImage(self.vs_img_resized)
        self.vs_label = tk.Label(self.root, image=self.vs_img, bg="#b28652")
        self.vs_label.place(x=180, y=8)
        self.vs_label.image = self.vs_img
        #加载A属性界面按钮
        self.astats_btn = tk.Button(self.main_frame,text="A属性",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.aopen_state(self))
        self.astats_btn.place(x=10,y=430)
        #加载B属性界面按钮
        self.bstats_btn = tk.Button(self.main_frame,text="B属性",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.bopen_state(self))
        self.bstats_btn.place(x=310, y=430)
        # 加载攻击按钮
        self.aattack_btn = tk.Button(self.main_frame,text="攻击",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.aattack(self))
        self.aattack_btn.place(x=98,y=45)
        self.battack_btn = tk.Button(self.main_frame,text="攻击",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.amonsters(self))
        self.battack_btn.place(x=223, y=45)
        #加载打野怪按钮
        self.amonsters_btn = tk.Button(self.main_frame,text="打野怪",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.battack(self))
        self.amonsters_btn.place(x=10, y=45)
        self.bmonsters_btn = tk.Button(self.main_frame,text="打野怪",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :zcxmk.zcxmk1.bmonsters(self))
        self.bmonsters_btn.place(x=310,y=45)
        #加载装备选择按钮
        self.choose_equipment_btn = tk.Button(self.main_frame,text="装备选择",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=self.choose_equipment)
        self.choose_equipment_btn.place(x=161,y=380)
        #加载战斗开始按钮
        self.vs_start_btn = tk.Button(self.main_frame,text="开始战斗",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,command=lambda :self.start_pk(self))
        self.vs_start_btn.place(x=161,y=440)
        #加载A主动装备框架
        self.aactive_equipment_page = 0
        self.aactive_equipment_frame = tk.Frame(self.main_frame,bg="#E63946", bd=3, relief="solid",width=165,height=230)
        self.aten_hero_kill = tk.Button(self.aactive_equipment_frame, text="切换", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a10hero_activeskill)
        self.aten_hero_kill2 = tk.Button(self.aactive_equipment_frame, text="破甲", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a11hero_activeskill)
        self.aten_hero_kill3 = tk.Button(self.aactive_equipment_frame, text="换位", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a17hero_activeskill)
        self.aten_hero_kill4 = tk.Button(self.aactive_equipment_frame, text="开大", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a22hero_activeskill)
        self.aten_hero_kill5 = tk.Button(self.aactive_equipment_frame, text="狙击", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a23hero_activeskill)
        self.aten_hero_kill6 = tk.Button(self.aactive_equipment_frame, text="盾击", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a25hero_activeskill)
        self.aten_hero_kill7 = tk.Button(self.aactive_equipment_frame, text="强化", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a29hero_activeskill)
        self.aten_hero_kill8 = tk.Button(self.aactive_equipment_frame, text="背摔", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a31hero_activeskill)
        self.aten_hero_kill9 = tk.Button(self.aactive_equipment_frame, text="法天象地", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a32hero_activeskill)
        self.aten_hero_kill10 = tk.Button(self.aactive_equipment_frame, text="苍穹", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a50hero_activeskill)
        self.aten_hero_kill11 = tk.Button(self.aactive_equipment_frame, text="弱化", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a51hero_activeskill)
        self.aten_hero_kill12 = tk.Button(self.aactive_equipment_frame, text="晕眩", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a52hero_activeskill)
        self.aten_hero_kill13 = tk.Button(self.aactive_equipment_frame, text="血手", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a60hero_activeskill)
        self.aten_hero_kill14 = tk.Button(self.aactive_equipment_frame, text="疾跑", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a65hero_activeskill)
        self.aten_hero_kill15 = tk.Button(self.aactive_equipment_frame, text="减抗", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a72hero_activeskill)
        self.aten_hero_kill16 = tk.Button(self.aactive_equipment_frame, text="狂暴", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a83hero_activeskill)
        self.aten_hero_kill17 = tk.Button(self.aactive_equipment_frame, text="切换", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.a27hero_activeskill)
        self.aactive_equipment_frame.place(x=10,y=120)
        self.aactive_equipment_leftbtn = tk.Button(self.aactive_equipment_frame,text="<",font=("黑体", 14, "bold"),bg="#444", fg="white", width=2,command=lambda :zcxmk.zcxmk1.aturnleft_page(self))
        self.aactive_equipment_leftbtn.place(x=0,y=191)
        self.aactive_equipment_rightbtn = tk.Button(self.aactive_equipment_frame, text=">", font=("黑体", 14, "bold"),bg="#444", fg="white", width=2,command=lambda :zcxmk.zcxmk1.aturnright_page(self))
        self.aactive_equipment_rightbtn.place(x=127, y=191)

        # 加载B主动装备框架
        self.bactive_equipment_page = 0
        self.bactive_equipment_frame = tk.Frame(self.main_frame, bg="#E63946", bd=3, relief="solid", width=165,height=230)
        self.bten_hero_kill = tk.Button(self.bactive_equipment_frame, text="切换", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b10hero_activeskill)
        self.bten_hero_kill2 = tk.Button(self.bactive_equipment_frame, text="破甲", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b11hero_activeskill)
        self.bten_hero_kill3 = tk.Button(self.bactive_equipment_frame, text="换位", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b17hero_activeskill)
        self.bten_hero_kill4 = tk.Button(self.bactive_equipment_frame, text="开大", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b22hero_activeskill)
        self.bten_hero_kill5 = tk.Button(self.bactive_equipment_frame, text="狙击", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b23hero_activeskill)
        self.bten_hero_kill6 = tk.Button(self.bactive_equipment_frame, text="盾击", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b25hero_activeskill)
        self.bten_hero_kill7 = tk.Button(self.bactive_equipment_frame, text="强化", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b29hero_activeskill)
        self.bten_hero_kill8 = tk.Button(self.bactive_equipment_frame, text="背摔", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b31hero_activeskill)
        self.bten_hero_kill9 = tk.Button(self.bactive_equipment_frame, text="法天象地", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b32hero_activeskill)
        self.bten_hero_kill10 = tk.Button(self.bactive_equipment_frame, text="苍穹", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b50hero_activeskill)
        self.bten_hero_kill11 = tk.Button(self.bactive_equipment_frame, text="弱化", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b51hero_activeskill)
        self.bten_hero_kill12 = tk.Button(self.bactive_equipment_frame, text="晕眩", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b52hero_activeskill)
        self.bten_hero_kill13 = tk.Button(self.bactive_equipment_frame, text="血手", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b60hero_activeskill)
        self.bten_hero_kill14 = tk.Button(self.bactive_equipment_frame, text="疾跑", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b65hero_activeskill)
        self.bten_hero_kill15 = tk.Button(self.bactive_equipment_frame, text="减抗", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b72hero_activeskill)
        self.bten_hero_kill16 = tk.Button(self.bactive_equipment_frame, text="狂暴", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b83hero_activeskill)
        self.bten_hero_kill17 = tk.Button(self.bactive_equipment_frame, text="切换", font=("微软雅黑", 10, "bold"), width=6,height=1, relief="raised", bd=3,command=self.b27hero_activeskill)
        self.bactive_equipment_frame.place(x=221, y=120)
        self.bactive_equipment_leftbtn = tk.Button(self.bactive_equipment_frame, text="<", font=("黑体", 14, "bold"),bg="#444", fg="white", width=2,command=lambda :zcxmk.zcxmk1.bturnleft_page(self))
        self.bactive_equipment_leftbtn.place(x=0, y=191)
        self.bactive_equipment_rightbtn = tk.Button(self.bactive_equipment_frame, text=">", font=("黑体", 14, "bold"),bg="#444", fg="white", width=2,command=lambda :zcxmk.zcxmk1.bturnright_page(self))
        self.bactive_equipment_rightbtn.place(x=127, y=191)

    def choose_equipment(self):
        if hasattr(self, "choose_equipment_window") and self.choose_equipment_window.winfo_exists():
            self.choose_equipment_window.lift()
            return
        winsound.PlaySound(self.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        self.choose_equipment_window = tk.Toplevel(self.root)
        self.choose_equipment_window.title("装备选择窗口")
        self.choose_equipment_window.geometry('600x400+100+100')
        self.choose_equipment_window.resizable(width=False, height=False)
        #创建装备选择界面的框架
        self.choose_equipment_window_frame = tk.Frame(self.choose_equipment_window, bg="#ffffff", bd=3, relief="solid")
        self.choose_equipment_window_frame.pack(fill="both", expand=True)
        #创建选项卡的
        self.choose_equipment_window_notebook = ttk.Notebook(self.choose_equipment_window_frame)
        self.choose_equipment_window_notebook.pack(fill="both",expand=True)
        """创建选项卡的第一页"""
        self.choose_equipment_window_notebook_tab1 = ttk.Frame(self.choose_equipment_window_notebook)
        self.choose_equipment_window_notebook.add(self.choose_equipment_window_notebook_tab1, text="第一页")
        #创建选项卡第一页的框架
        self.choose_equipment_window_notebook_tab1_frame = tk.Frame(self.choose_equipment_window_notebook_tab1, bg="#b28652", bd=3, relief="solid")
        self.choose_equipment_window_notebook_tab1_frame.pack(fill="both",expand=True)
        #创建英雄孙悟空选择按钮  #第一行
        self.choose_hero_btn_1 = tk.Button(self.choose_equipment_window_notebook_tab1_frame,text="孙悟空",font=("微软雅黑",10,"bold"),width=8,height=2,relief="raised",bd=3,bg="#ff0000",cursor = "hand2",activebackground="#b28652",command=lambda:self.sure_equipment(1))
        self.choose_hero_btn_1.place(x=10,y=10)
        # 创建英雄马超选择按钮
        self.choose_hero_btn_2 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="马超",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(2))
        self.choose_hero_btn_2.place(x=90, y=10)
        # 创建英雄典韦选择按钮
        self.choose_hero_btn_3 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="典韦",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(3))
        self.choose_hero_btn_3.place(x=170, y=10)
        # 创建英雄貂蝉选择按钮
        self.choose_hero_btn_4 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="貂蝉",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(4))
        self.choose_hero_btn_4.place(x=250, y=10)
        # 创建英雄狂铁选择按钮
        self.choose_hero_btn_5 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="狂铁",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(5))
        self.choose_hero_btn_5.place(x=330, y=10)
        # 创建英雄鲁班选择按钮
        self.choose_hero_btn_6 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="鲁班",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(6))
        self.choose_hero_btn_6.place(x=410, y=10)
        # 创建英雄孙策选择按钮
        self.choose_hero_btn_7 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="孙策",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(7))
        self.choose_hero_btn_7.place(x=490, y=10)
        # 创建英雄马可选择按钮  #第二行
        self.choose_hero_btn_8 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="马可",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(8))
        self.choose_hero_btn_8.place(x=10, y=70)
        # 创建英雄吕布选择按钮
        self.choose_hero_btn_9 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="吕布",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(9))
        self.choose_hero_btn_9.place(x=90, y=70)
        # 创建英雄木兰选择按钮
        self.choose_hero_btn_10 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="木兰",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(10))
        self.choose_hero_btn_10.place(x=170, y=70)
        # 创建英雄孙尚香选择按钮
        self.choose_hero_btn_11 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="孙尚香",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(11))
        self.choose_hero_btn_11.place(x=250, y=70)
        # 创建英雄澜选择按钮
        self.choose_hero_btn_12 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="澜",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(12))
        self.choose_hero_btn_12.place(x=330, y=70)
        # 创建英雄赵云选择按钮
        self.choose_hero_btn_13 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="赵云",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(13))
        self.choose_hero_btn_13.place(x=410, y=70)
        # 创建英雄蒙恬选择按钮
        self.choose_hero_btn_14 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="蒙恬",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(14))
        self.choose_hero_btn_14.place(x=490, y=70)
        # 创建英雄诸葛亮选择按钮  #第三行
        self.choose_hero_btn_15 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="诸葛亮",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(15))
        self.choose_hero_btn_15.place(x=10, y=130)
        # 创建英雄关羽选择按钮
        self.choose_hero_btn_16 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="关羽",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(16))
        self.choose_hero_btn_16.place(x=90, y=130)
        # 创建英雄元歌选择按钮
        self.choose_hero_btn_17 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="元歌",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(17))
        self.choose_hero_btn_17.place(x=170, y=130)
        # 创建英雄镜选择按钮
        self.choose_hero_btn_18 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="镜",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(18))
        self.choose_hero_btn_18.place(x=250, y=130)
        # 创建英雄项羽选择按钮
        self.choose_hero_btn_19 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="项羽",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(19))
        self.choose_hero_btn_19.place(x=330, y=130)
        # 创建英雄程咬金选择按钮
        self.choose_hero_btn_20 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="程咬金",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(20))
        self.choose_hero_btn_20.place(x=410, y=130)
        # 创建英雄虞姬选择按钮
        self.choose_hero_btn_21 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="虞姬",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(21))
        self.choose_hero_btn_21.place(x=490, y=130)
        # 创建英雄司空震选择按钮  #第四行
        self.choose_hero_btn_22 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="司空震",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(22))
        self.choose_hero_btn_22.place(x=10, y=190)
        # 创建英雄百里守约选择按钮
        self.choose_hero_btn_23 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="百里守约",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(23))
        self.choose_hero_btn_23.place(x=90, y=190)
        # 创建英雄公孙离选择按钮
        self.choose_hero_btn_24 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="公孙离",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(24))
        self.choose_hero_btn_24.place(x=170, y=190)
        # 创建英雄盾山选择按钮
        self.choose_hero_btn_25 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="达摩",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(25))
        self.choose_hero_btn_25.place(x=250, y=190)
        # 创建英雄白起选择按钮
        self.choose_hero_btn_26 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="白起",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(26))
        self.choose_hero_btn_26.place(x=330, y=190)
        # 创建英雄裴擒虎选择按钮
        self.choose_hero_btn_27 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="裴擒虎",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(27))
        self.choose_hero_btn_27.place(x=410, y=190)
        # 创建英雄橘右京选择按钮
        self.choose_hero_btn_28 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="橘右京",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(28))
        self.choose_hero_btn_28.place(x=490, y=190)
        # 创建英雄伽罗选择按钮  #第五行
        self.choose_hero_btn_23 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="伽罗",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(29))
        self.choose_hero_btn_23.place(x=10, y=250)
        # 创建英雄妲己选择按钮
        self.choose_hero_btn_24 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="妲己",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(30))
        self.choose_hero_btn_24.place(x=90, y=250)
        # 创建英雄百里玄策选择按钮
        self.choose_hero_btn_25 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="百里玄策",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(31))
        self.choose_hero_btn_25.place(x=170, y=250)
        # 创建英雄杨戬选择按钮
        self.choose_hero_btn_26 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="杨戬",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(32))
        self.choose_hero_btn_26.place(x=250, y=250)
        # 创建英雄耀选择按钮
        self.choose_hero_btn_27 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="耀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#ff0000", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(33))
        self.choose_hero_btn_27.place(x=330, y=250)
        # 创建装备无尽战刃选择按钮
        self.choose_hero_btn_28 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="无尽战刃",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(34))
        self.choose_hero_btn_28.place(x=410, y=250)
        # 创建装备反伤刺甲选择按钮
        self.choose_hero_btn_29 = tk.Button(self.choose_equipment_window_notebook_tab1_frame, text="反伤刺甲",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(35))
        self.choose_hero_btn_29.place(x=490, y=250)
        """创建选项卡第二页"""
        self.choose_equipment_window_notebook_tab2 = ttk.Frame(self.choose_equipment_window_notebook)
        self.choose_equipment_window_notebook.add(self.choose_equipment_window_notebook_tab2, text="第二页")
        #创建选项卡第二页框架
        self.choose_equipment_window_notebook_tab2_frame = tk.Frame(self.choose_equipment_window_notebook_tab2,bg="#b28652", bd=3, relief="solid")
        self.choose_equipment_window_notebook_tab2_frame.pack(fill="both", expand=True)
        # 创建装备碎星锤选择按钮  #第一行
        self.choose_hero_btn_30 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="碎星锤",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(36))
        self.choose_hero_btn_30.place(x=10, y=10)
        # 创建装备暗影战斧选择按钮
        self.choose_hero_btn_31 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="暗影战斧",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(37))
        self.choose_hero_btn_31.place(x=90, y=10)
        # 创建装备破军选择按钮
        self.choose_hero_btn_33 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="破军",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(38))
        self.choose_hero_btn_33.place(x=170, y=10)
        # 创建装备吸血刀选择按钮
        self.choose_hero_btn_34 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="吸血刀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(39))
        self.choose_hero_btn_34.place(x=250, y=10)
        # 创建装备暴烈之甲选择按钮
        self.choose_hero_btn_35 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="暴裂之甲",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(40))
        self.choose_hero_btn_35.place(x=330, y=10)
        # 创建装备极速之靴选择按钮
        self.choose_hero_btn_36 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="极速之靴",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(41))
        self.choose_hero_btn_36.place(x=410, y=10)
        # 创建装备末世选择按钮
        self.choose_hero_btn_37 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="末世",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(42))
        self.choose_hero_btn_37.place(x=490, y=10)
        # 创建装备霸者重装选择按钮  #第二行
        self.choose_hero_btn_38 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="霸者重装",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(43))
        self.choose_hero_btn_38.place(x=10, y=70)
        # 创建装备不祥征兆选择按钮
        self.choose_hero_btn_39 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="不祥征兆",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(44))
        self.choose_hero_btn_39.place(x=90, y=70)
        # 创建装备宗师之力选择按钮
        self.choose_hero_btn_40 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="宗师之力",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(45))
        self.choose_hero_btn_40.place(x=170, y=70)
        # 创建装备血地攻杀选择按钮
        self.choose_hero_btn_41 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="血地攻杀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(46))
        self.choose_hero_btn_41.place(x=250, y=70)
        # 创建装备蓄力打击选择按钮
        self.choose_hero_btn_42 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="蓄力打击",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(47))
        self.choose_hero_btn_42.place(x=330, y=70)
        # 创建装备暴击晶石选择按钮
        self.choose_hero_btn_43 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="暴击晶石",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(48))
        self.choose_hero_btn_43.place(x=410, y=70)
        # 创建装备不死鸟之眼选择按钮
        self.choose_hero_btn_44 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="不死鸟之眼",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(49))
        self.choose_hero_btn_44.place(x=490, y=70)
        # 创建装备苍穹选择按钮  #第三行
        self.choose_hero_btn_45 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="苍穹",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(50))
        self.choose_hero_btn_45.place(x=10, y=130)
        # 创建装备弱化选择按钮
        self.choose_hero_btn_46 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="弱化",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(51))
        self.choose_hero_btn_46.place(x=90, y=130)
        # 创建装备晕眩选择按钮
        self.choose_hero_btn_47 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="晕眩",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(52))
        self.choose_hero_btn_47.place(x=170, y=130)
        # 创建装备极寒风暴选择按钮
        self.choose_hero_btn_48 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="极寒风暴",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(53))
        self.choose_hero_btn_48.place(x=250, y=130)
        # 创建装备破晓选择按钮
        self.choose_hero_btn_49 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="破晓",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(54))
        self.choose_hero_btn_49.place(x=330, y=130)
        # 创建装备绝望护盾选择按钮
        self.choose_hero_btn_50 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="绝望护盾",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(55))
        self.choose_hero_btn_50.place(x=410, y=130)
        # 创建装备三梭军刺选择按钮
        self.choose_hero_btn_51 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="三梭军刺",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(56))
        self.choose_hero_btn_51.place(x=490, y=130)
        # 创建装备守卫之灵选择按钮  #第四行
        self.choose_hero_btn_52 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="守卫之灵",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(57))
        self.choose_hero_btn_52.place(x=10, y=190)
        # 创建装备制裁之刃选择按钮
        self.choose_hero_btn_53 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="制裁之刃",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(58))
        self.choose_hero_btn_53.place(x=90, y=190)
        # 创建装备红莲斗篷选择按钮
        self.choose_hero_btn_54 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="红莲斗篷",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(59))
        self.choose_hero_btn_54.place(x=170, y=190)
        # 创建装备血手选择按钮
        self.choose_hero_btn_55 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="血手",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(60))
        self.choose_hero_btn_55.place(x=250, y=190)
        # 创建装备烈火刃选择按钮
        self.choose_hero_btn_56 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="烈火刃",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(61))
        self.choose_hero_btn_56.place(x=330, y=190)
        # 创建装备凝冰之息选择按钮
        self.choose_hero_btn_57 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="凝冰之息",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(62))
        self.choose_hero_btn_57.place(x=410, y=190)
        # 创建装备破盾晶石选择按钮
        self.choose_hero_btn_58 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="破盾晶石",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(63))
        self.choose_hero_btn_58.place(x=490, y=190)
        # 创建装备野区精灵选择按钮  #第五行
        self.choose_hero_btn_59 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="野区精灵",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(64))
        self.choose_hero_btn_59.place(x=10, y=250)
        # 创建装备疾跑选择按钮
        self.choose_hero_btn_60 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="疾跑",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(65))
        self.choose_hero_btn_60.place(x=90, y=250)
        # 创建装备护手选择按钮
        self.choose_hero_btn_61 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="护手",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(66))
        self.choose_hero_btn_61.place(x=170, y=250)
        # 创建装备龙鳞甲选择按钮
        self.choose_hero_btn_62 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="龙鳞甲",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(67))
        self.choose_hero_btn_62.place(x=250, y=250)
        # 创建装备反击荣耀选择按钮
        self.choose_hero_btn_63 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="反击荣耀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(68))
        self.choose_hero_btn_63.place(x=330, y=250)
        # 创建装备名刀司命选择按钮
        self.choose_hero_btn_64 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="名刀司命",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(69))
        self.choose_hero_btn_64.place(x=410, y=250)
        # 创建装备野刀选择按钮
        self.choose_hero_btn_65 = tk.Button(self.choose_equipment_window_notebook_tab2_frame, text="野刀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(70))
        self.choose_hero_btn_65.place(x=490, y=250)
        """创建选项卡第三页"""
        self.choose_equipment_window_notebook_tab3 = ttk.Frame(self.choose_equipment_window_notebook)
        self.choose_equipment_window_notebook.add(self.choose_equipment_window_notebook_tab3, text="第三页")
        # 创建选项卡第三页框架
        self.choose_equipment_window_notebook_tab3_frame = tk.Frame(self.choose_equipment_window_notebook_tab3,bg="#b28652", bd=3, relief="solid")
        self.choose_equipment_window_notebook_tab3_frame.pack(fill="both", expand=True)
        # 创建装备因果报应选择按钮  #第一行
        self.choose_hero_btn_66 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="因果报应",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(71))
        self.choose_hero_btn_66.place(x=10, y=10)
        # 创建装备减抗石选择按钮
        self.choose_hero_btn_67 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="减抗石",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(72))
        self.choose_hero_btn_67.place(x=90, y=10)
        # 创建装备反噬选择按钮
        self.choose_hero_btn_68 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="反噬",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(73))
        self.choose_hero_btn_68.place(x=170, y=10)
        # 创建装备充能之石选择按钮
        self.choose_hero_btn_69 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="充能之石",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(74))
        self.choose_hero_btn_69.place(x=250, y=10)
        # 创建装备暴吸刀选择按钮
        self.choose_hero_btn_70 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="暴吸刀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(75))
        self.choose_hero_btn_70.place(x=330, y=10)
        # 创建装备暴击手环选择按钮
        self.choose_hero_btn_71 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="暴击手环",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(76))
        self.choose_hero_btn_71.place(x=410, y=10)
        # 创建装备先知选择按钮
        self.choose_hero_btn_72 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="先知",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(77))
        self.choose_hero_btn_72.place(x=490, y=10)
        # 创建装备肉野刀选择按钮  #第三行
        self.choose_hero_btn_73 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="肉野刀",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(78))
        self.choose_hero_btn_73.place(x=10, y=70)
        # 创建装备回响之杖选择按钮
        self.choose_hero_btn_74 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="回响之杖",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(79))
        self.choose_hero_btn_74.place(x=90, y=70)
        # 创建装备风暴大剑选择按钮
        self.choose_hero_btn_75 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="风暴大剑",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(80))
        self.choose_hero_btn_75.place(x=170, y=70)
        # 创建装备回血之心选择按钮
        self.choose_hero_btn_76 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="回血之心",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(81))
        self.choose_hero_btn_76.place(x=250, y=70)
        # 创建装备破碎战甲选择按钮
        self.choose_hero_btn_77 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="破碎战甲",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(82))
        self.choose_hero_btn_77.place(x=330, y=70)
        # 创建装备狂暴选择按钮
        self.choose_hero_btn_78 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="狂暴",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(83))
        self.choose_hero_btn_78.place(x=410, y=70)
        # 创建装备碎盾皿选择按钮
        self.choose_hero_btn_79 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="碎盾皿",font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,bg="#0000ff", cursor="hand2", activebackground="#b28652",command=lambda:self.sure_equipment(84))
        self.choose_hero_btn_79.place(x=490, y=70)
        # 创建装备武器数据分析按钮
        self.choose_hero_btn_80 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="A数据分析",font=("微软雅黑", 10, "bold"), width=68, height=2, relief="raised", bd=3,bg="#00ff00", cursor="hand2", activebackground="#b28652",command=lambda:zcxmk.zcxmk2.agfx(a))
        self.choose_hero_btn_80.place(x=10, y=130)
        # 创建装备武器数据分析按钮
        self.choose_hero_btn_81 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="B数据分析",font=("微软雅黑", 10, "bold"), width=68, height=2, relief="raised", bd=3,bg="#00ff00", cursor="hand2", activebackground="#b28652",command=lambda:zcxmk.zcxmk2.bgfx(a))
        self.choose_hero_btn_81.place(x=10, y=190)
        # 创建傀儡按钮
        self.choose_hero_btn_82 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="射手傀儡",
                                            font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,
                                            bg="#00ff00", cursor="hand2", activebackground="#b28652",
                                            command=lambda:self.sure_equipment(85))
        self.choose_hero_btn_82.place(x=10, y=250)
        self.choose_hero_btn_83 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="刺客傀儡",
                                            font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,
                                            bg="#00ff00", cursor="hand2", activebackground="#b28652",
                                            command=lambda: self.sure_equipment(86))
        self.choose_hero_btn_83.place(x=90, y=250)
        self.choose_hero_btn_83 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="战士傀儡",
                                            font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,
                                            bg="#00ff00", cursor="hand2", activebackground="#b28652",
                                            command=lambda: self.sure_equipment(87))
        self.choose_hero_btn_83.place(x=170, y=250)
        self.choose_hero_btn_84 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="坦克傀儡",
                                            font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,
                                            bg="#00ff00", cursor="hand2", activebackground="#b28652",
                                            command=lambda: self.sure_equipment(88))
        self.choose_hero_btn_84.place(x=250, y=250)
        self.choose_hero_btn_85 = tk.Button(self.choose_equipment_window_notebook_tab3_frame, text="肉坦战士",
                                            font=("微软雅黑", 10, "bold"), width=8, height=2, relief="raised", bd=3,
                                            bg="#00ff00", cursor="hand2", activebackground="#b28652",
                                            command=lambda: self.sure_equipment(89))
        self.choose_hero_btn_85.place(x=330, y=250)
    def sure_equipment(self,num):
        winsound.PlaySound(self.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        self.sure_equipment_window = tk.Toplevel(self.choose_equipment_window)
        self.sure_equipment_window.title("装备确认窗口")
        self.sure_equipment_window.geometry('300x300+100+100')
        self.sure_equipment_window.resizable(width=False, height=False)
        # 创建装备选择界面的框架
        self.sure_equipment_window_frame = tk.Frame(self.sure_equipment_window, bg="#b28652", bd=3, relief="solid")
        self.sure_equipment_window_frame.pack(fill="both", expand=True)
        #创建玩家分类
        self.player = StringVar()
        self.player.set("A")
        self.AplayerA = tk.Radiobutton(self.sure_equipment_window_frame, text="玩家A", value="A", variable=self.player, command=self.selectab)
        self.AplayerA.place(x=10,y=10)
        self.BplayerB = tk.Radiobutton(self.sure_equipment_window_frame, text="玩家B", value="B", variable=self.player, command=self.selectab)
        self.BplayerB.place(x=225, y=10)
        #创建确定按钮
        self.sure_btn = tk.Button(self.sure_equipment_window_frame,text="确定",font=("微软雅黑", 10, "bold"), width=34, height=2, relief="raised", bd=3,bg="#ffffff", cursor="hand2", activebackground="#b28652",command=lambda :self.real_sure(num,self.player.get()))
        self.sure_btn.place(x=5,y=150)

    def selectab(self):
        print("你选了:", self.player.get())
    def real_sure(self,num,player):
        winsound.PlaySound(self.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        if self.battle_started:
            messagebox.showwarning("提示", "战斗已开始，无法再修改英雄或装备")
            self.sure_equipment_window.destroy()
            return
        if player == "A":
            if 1 <= num <= 33 and self.Ahero != 0:
                messagebox.showwarning("提示", "玩家A已选择过英雄，请勿重复叠加选择")
                self.sure_equipment_window.destroy()
                return
            if 34 <= num <= 84 and 0 not in self.Aequipment_list:
                messagebox.showwarning("提示", "玩家A装备栏已满（最多6件）")
                self.sure_equipment_window.destroy()
                return
            if 85 <= num <= 89:
                messagebox.showwarning("提示", "傀儡仅支持选择给玩家B")
                self.sure_equipment_window.destroy()
                return
            if num == 1:
                self.Ahero = 1
                self.Amax_HP += 4200
                self.Aphysical_attack += 350
                self.Aphysical_defense += 240
                self.Acritical_rate += 35
            elif num == 2:
                self.Ahero = 2
                self.Amax_HP += 3800
                self.Aphysical_attack += 330
                self.Aphysical_defense += 230
                self.Amovement_speed += 1800
            elif num == 3:
                self.Ahero = 3
                self.Amax_HP += 4200
                self.Aphysical_attack += 300
                self.Aphysical_defense += 400
                self.Aphysical_lifesteal += 35
            elif num == 4:
                self.Ahero = 4
                self.Amax_HP += 3700
                self.Aphysical_attack += 150
                self.Aphysical_defense += 260
                self.Amovement_speed += 3200
            elif num == 5:
                self.Ahero = 5
                self.Amax_HP += 3600
                self.Aphysical_attack += 350
                self.Aphysical_defense += 220
            elif num == 6:
                self.Ahero = 6
                self.Amax_HP += 3500
                self.Aphysical_attack += 280
                self.Aphysical_defense += 160
            elif num == 7:
                self.Ahero = 7
                self.Amax_HP += 4600
                self.Aphysical_attack += 220
                self.Aphysical_defense += 360
                self.Aphysical_penetration_percentage += 35
            elif num == 8:
                self.Ahero = 8
                self.Amax_HP += 3300
                self.Aphysical_attack += 420
                self.Aphysical_defense += 145
                self.Amovement_speed += 2900
            elif num == 9:
                self.Ahero = 9
                self.Amax_HP += 5200
                self.Aphysical_attack += 380
                self.Aphysical_defense += 450
            elif num == 10:
                self.Ahero = 10
                self.Amax_HP += 4500
                self.Aphysical_attack += 375
                self.Aphysical_defense += 330
                self.Aphysical_penetration_percentage += 10
            elif num == 11:
                self.Ahero = 11
                self.Amax_HP += 3600
                self.Aphysical_attack += 370
                self.Aphysical_defense += 220
                self.Amovement_speed += 2200
            elif num == 12:
                self.Ahero = 12
                self.Amax_HP += 4600
                self.Aphysical_attack += 300
                self.Aphysical_defense += 220
                self.Amovement_speed += 500
                self.Adamage_bonus -= 40
            elif num == 13:
                self.Ahero = 13
                self.Amax_HP += 3600
                self.Aphysical_attack += 350
                self.Aphysical_defense += 220
            elif num == 14:
                self.Ahero = 14
                self.Amax_HP += 4200
                self.Aphysical_attack += 300
                self.Aphysical_defense += 220
            elif num == 15:
                self.Ahero = 15
                self.Amax_HP += 4600
                self.Aphysical_attack += 400
                self.Aphysical_defense += 400
            elif num == 16:
                self.Ahero = 16
                self.Amax_HP += 4400
                self.Aphysical_attack += 300
                self.Aphysical_defense += 220
                self.Acritical_rate -= 60
            elif num == 17:
                self.Ahero = 17
                self.Amax_HP += 2500
                self.Aphysical_attack += 480
                self.Aphysical_defense += 50
            elif num == 18:
                self.Ahero = 18
                self.Amax_HP += 4400
                self.Aphysical_attack += 450
                self.Aphysical_defense += 120
                self.Alifesteal_bonus -= 100
            elif num == 19:
                self.Ahero = 19
                self.Amax_HP += 4700
                self.Aphysical_attack += 200
                self.Aphysical_defense += 450
            elif num == 20:
                self.Ahero = 20
                self.Amax_HP += 4700
                self.Aphysical_attack += 260
                self.Aphysical_defense += 480
            elif num == 21:
                self.Ahero = 21
                self.Amax_HP += 3400
                self.Aphysical_attack += 340
                self.Aphysical_defense += 150
            elif num == 22:
                self.Ahero = 22
                self.Amax_HP += 4300
                self.Aphysical_attack += 310
                self.Aphysical_defense += 300
            elif num == 23:
                self.Ahero = 23
                self.Amax_HP += 3900
                self.Aphysical_attack += 540
                self.Aphysical_defense += 220
                self.Acritical_rate -= 100
            elif num == 24:
                self.Ahero = 24
                self.Amax_HP += 3500
                self.Aphysical_attack += 390
                self.Aphysical_defense += 320
            elif num == 25:
                self.Ahero = 25
                self.Amax_HP += 5000
                self.Aphysical_attack += 450
                self.Aphysical_defense += 290
            elif num == 26:
                self.Ahero = 26
                self.Amax_HP += 5200
                self.Aphysical_attack += 320
                self.Aphysical_defense += 440
            elif num == 27:
                self.Ahero = 27
                self.Amax_HP += 3800
                self.Aphysical_attack += 370
                self.Aphysical_defense += 220
            elif num == 28:
                self.Ahero = 28
                self.Amax_HP += 4400
                self.Aphysical_attack += 480
                self.Aphysical_defense += 120
            elif num == 29:
                self.Ahero = 29
                self.Amax_HP += 3200
                self.Aphysical_attack += 360
                self.Aphysical_defense += 240
            elif num == 30:
                self.Ahero = 30
                self.Amax_HP += 1900
                self.Aphysical_attack += 150
                self.Aphysical_defense += 80
                self.Aguardian_angel += 8
            elif num == 31:
                self.Ahero = 31
                self.Amax_HP += 3800
                self.Aphysical_attack += 420
                self.Aphysical_defense += 160
            elif num == 32:
                self.Ahero = 32
                self.Amax_HP += 5000
                self.Aphysical_attack += 330
                self.Aphysical_defense += 200
            elif num == 33:
                self.Ahero = 33
                self.Amax_HP += 4200
                self.Aphysical_attack += 400
                self.Aphysical_defense += 180
            elif num == 34:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 34
                        self.Aphysical_attack += 110
                        self.Acritical_rate += 20
                        self.Acritical_damage += 25
                        break
                    m += 1
            elif num == 35:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 35
                        self.Aphysical_attack += 30
                        self.Aphysical_defense += 360
                        break
                    m += 1
            elif num == 36:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 36
                        self.Aphysical_attack += 95
                        self.Aphysical_penetration_percentage += 30
                        self.Acritical_rate += 5
                        break
                    m += 1
            elif num == 37:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 37
                        self.Aphysical_attack += 85
                        self.Amax_HP += 1050
                        self.Aphysical_penetration_random_min += 140
                        self.Aphysical_penetration_random_max += 160
                        break
                    m += 1
            elif num == 38:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 38
                        self.Aphysical_attack += 220
                        self.Acritical_rate += 5
                        break
                    m += 1
            elif num == 39:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 39
                        self.Aphysical_attack += 100
                        self.Amax_HP += 500
                        self.Aphysical_lifesteal += 25
                        break
                    m += 1
            elif num == 40:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 40
                        self.Aphysical_attack += 30
                        self.Amax_HP += 900
                        self.Aphysical_defense += 220
                        self.Amovement_speed += 500
                        break
                    m += 1
            elif num == 41:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 41
                        self.Amax_HP += 700
                        self.Aphysical_defense += 180
                        self.Amovement_speed += 3300
                        break
                    m += 1
            elif num == 42:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 42
                        self.Aphysical_attack += 60
                        self.Aphysical_lifesteal += 10
                        break
                    m += 1
            elif num == 43:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 43
                        self.Amax_HP += 3000
                        self.Aphysical_defense += 100
                        break
                    m += 1
            elif num == 44:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 44
                        self.Amax_HP += 1200
                        self.Aphysical_defense += 270
                        break
                    m += 1
            elif num == 45:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 45
                        self.Amax_HP += 500
                        self.Aphysical_attack += 80
                        self.Acritical_rate += 20
                        break
                    m += 1
            elif num == 46:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 46
                        self.Amax_HP += 300
                        break
                    m += 1
            elif num == 47:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 47
                        self.Amax_HP += 300
                        break
                    m += 1
            elif num == 48:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 48
                        self.Acritical_rate += 40
                        self.Acritical_damage += 30
                        break
                    m += 1
            elif num == 49:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 49
                        self.Amax_HP += 1200
                        self.Aphysical_defense += 240
                        break
                    m += 1
            elif num == 50:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 50
                        self.Amax_HP += 500
                        self.Aphysical_attack += 100
                        break
                    m += 1
            elif num == 51:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 51
                        self.Amax_HP += 800
                        self.Aphysical_defense += 250
                        break
                    m += 1
            elif num == 52:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 52
                        self.Amax_HP += 1600
                        break
                    m += 1
            elif num == 53:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 53
                        self.Aphysical_defense += 360
                        break
                    m += 1
            elif num == 54:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 54
                        self.Amax_HP += 300
                        break
                    m += 1
            elif num == 55:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 55
                        self.Amax_HP += 500
                        self.Aphysical_attack += 60
                        self.Aphysical_defense += 120
                        self.Aguardian_angel += 1
                        break
                    m += 1
            elif num == 56:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 56
                        self.Aphysical_penetration_percentage += 15
                        self.Acritical_rate += 35
                        self.Acritical_damage += 10
                        break
                    m += 1
            elif num == 57:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 57
                        self.Amax_HP += 600
                        self.Aphysical_defense += 500
                        break
                    m += 1
            elif num == 58:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 58
                        self.Amax_HP += 500
                        self.Aphysical_attack += 100
                        self.Aphysical_lifesteal += 15
                        break
                    m += 1
            elif num == 59:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 59
                        self.Amax_HP += 1000
                        self.Aphysical_defense += 240
                        break
                    m += 1
            elif num == 60:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 60
                        self.Amax_HP += 1000
                        self.Aphysical_attack += 40
                        break
                    m += 1
            elif num == 61:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 61
                        self.Amax_HP += 1200
                        self.Aphysical_attack += 120
                        break
                    m += 1
            elif num == 62:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 62
                        self.Amax_HP += 800
                        self.Aphysical_attack += 60
                        self.Aphysical_defense += 120
                        break
                    m += 1
            elif num == 63:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 63
                        self.Amax_HP += 1100
                        self.Aphysical_attack += 50
                        self.Aphysical_defense += 100
                        break
                    m += 1
            elif num == 64:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 64
                        self.Amax_HP += 1500
                        self.Aphysical_defense += 200
                        break
                    m += 1
            elif num == 65:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 65
                        self.Amax_HP += 1600
                        break
                    m += 1
            elif num == 66:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 66
                        self.Amax_HP += 500
                        self.Aphysical_attack += 30
                        self.Aphysical_defense += 160
                        break
                    m += 1
            elif num == 67:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 67
                        self.Amax_HP += 2500
                        self.Aphysical_defense += 950
                        break
                    m += 1
            elif num == 68:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 68
                        self.Amax_HP += 1500
                        self.Aphysical_defense += 240
                        break
                    m += 1
            elif num == 69:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 69
                        self.Aphysical_attack += 80
                        self.Asaber += 1
                        break
                    m += 1
            elif num == 70:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 70
                        self.Aphysical_attack += 100
                        self.Aphysical_penetration_random_min += 140
                        self.Aphysical_penetration_random_max += 160
                        self.Amovement_speed += 800
                        break
                    m += 1
            elif num == 71:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 71
                        self.Amax_HP += 900
                        self.Aphysical_defense += 250
                        break
                    m += 1
            elif num == 72:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 72
                        self.Amax_HP += 800
                        self.Aphysical_attack += 50
                        self.Aphysical_defense += 100
                        break
                    m += 1
            elif num == 73:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 73
                        self.Amax_HP += 1200
                        self.Aphysical_attack += 60
                        break
                    m += 1
            elif num == 74:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 74
                        self.Amax_HP += 300
                        break
                    m += 1
            elif num == 75:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 75
                        self.Acritical_rate += 35
                        self.Acritical_damage += 20
                        self.Aphysical_lifesteal += 20
                        break
                    m += 1
            elif num == 76:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 76
                        self.Amax_HP += 800
                        self.Acritical_damage += 150
                        break
                    m += 1
            elif num == 77:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 77
                        self.Amax_HP += 800
                        self.Ashield += 2000
                        break
                    m += 1
            elif num == 78:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 78
                        self.Amax_HP += 1100
                        self.Aphysical_defense += 220
                        self.Amovement_speed += 800
                        break
                    m += 1
            elif num == 79:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 79
                        self.Amax_HP += 800
                        self.Aphysical_defense += 150
                        self.Aphysical_attack += 50
                        break
                    m += 1
            elif num == 80:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 80
                        self.Aphysical_attack += 300
                        break
                    m += 1
            elif num == 81:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 81
                        self.Amax_HP += 450
                        self.Aphysical_defense += 180
                        break
                    m += 1
            elif num == 82:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 82
                        self.Amax_HP += 700
                        self.Aphysical_defense += 180
                        self.Aphysical_penetration_percentage += 20
                        self.Aphysical_penetration_random_min += 50
                        self.Aphysical_penetration_random_max += 100
                        break
                    m += 1
            elif num == 83:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 83
                        self.Amax_HP += 300
                        self.Aphysical_defense += 200
                        self.Aphysical_lifesteal += 15
                        break
                    m += 1
            elif num == 84:
                m = 1
                for i in self.Aequipment_list:
                    if i == 0:
                        self.Aequipment_list[m-1] = 84
                        self.Amax_HP += 800
                        self.Aphysical_defense += 220
                        break
                    m += 1
        else:
            if 1 <= num <= 33 and self.Bhero != 0:
                messagebox.showwarning("提示", "玩家B已经选择过英雄，请勿重复叠加选择")
                self.sure_equipment_window.destroy()
                return
            if 34 <= num <= 84 and 0 not in self.Bequipment_list:
                messagebox.showwarning("提示", "玩家B装备栏已满（最多6件）")
                self.sure_equipment_window.destroy()
                return
            if num == 1:
                self.Bhero = 1
                self.Bmax_HP += 4200
                self.Bphysical_attack += 350
                self.Bphysical_defense += 240
                self.Bcritical_rate += 35
            elif num == 2:
                self.Bhero = 2
                self.Bmax_HP += 3800
                self.Bphysical_attack += 330
                self.Bphysical_defense += 230
                self.Bmovement_speed += 1800
            elif num == 3:
                self.Bhero = 3
                self.Bmax_HP += 4200
                self.Bphysical_attack += 300
                self.Bphysical_defense += 400
                self.Bphysical_lifesteal += 35
            elif num == 4:
                self.Bhero = 4
                self.Bmax_HP += 3700
                self.Bphysical_attack += 150
                self.Bphysical_defense += 260
                self.Bmovement_speed += 3200
            elif num == 5:
                self.Bhero = 5
                self.Bmax_HP += 3600
                self.Bphysical_attack += 350
                self.Bphysical_defense += 220
            elif num == 6:
                self.Bhero = 6
                self.Bmax_HP += 3500
                self.Bphysical_attack += 280
                self.Bphysical_defense += 160
            elif num == 7:
                self.Bhero = 7
                self.Bmax_HP += 4600
                self.Bphysical_attack += 220
                self.Bphysical_defense += 360
                self.Bphysical_penetration_percentage += 35
            elif num == 8:
                self.Bhero = 8
                self.Bmax_HP += 3300
                self.Bphysical_attack += 420
                self.Bphysical_defense += 145
                self.Bmovement_speed += 2900
            elif num == 9:
                self.Bhero = 9
                self.Bmax_HP += 5200
                self.Bphysical_attack += 380
                self.Bphysical_defense += 450
            elif num == 10:
                self.Bhero = 10
                self.Bmax_HP += 4500
                self.Bphysical_attack += 375
                self.Bphysical_defense += 330
                self.Bphysical_penetration_percentage += 10
            elif num == 11:
                self.Bhero = 11
                self.Bmax_HP += 3600
                self.Bphysical_attack += 370
                self.Bphysical_defense += 220
                self.Bmovement_speed += 2200
            elif num == 12:
                self.Bhero = 12
                self.Bmax_HP += 4600
                self.Bphysical_attack += 300
                self.Bphysical_defense += 220
                self.Bmovement_speed += 500
                self.Bdamage_bonus -= 40
            elif num == 13:
                self.Bhero = 13
                self.Bmax_HP += 3600
                self.Bphysical_attack += 350
                self.Bphysical_defense += 220
            elif num == 14:
                self.Bhero = 14
                self.Bmax_HP += 4200
                self.Bphysical_attack += 300
                self.Bphysical_defense += 220
            elif num == 15:
                self.Bhero = 15
                self.Bmax_HP += 4600
                self.Bphysical_attack += 400
                self.Bphysical_defense += 400
            elif num == 16:
                self.Bhero = 16
                self.Bmax_HP += 4400
                self.Bphysical_attack += 300
                self.Bphysical_defense += 220
                self.Bcritical_rate -= 60
            elif num == 17:
                self.Bhero = 17
                self.Bmax_HP += 2500
                self.Bphysical_attack += 480
                self.Bphysical_defense += 50
            elif num == 18:
                self.Bhero = 18
                self.Bmax_HP += 4400
                self.Bphysical_attack += 450
                self.Bphysical_defense += 120
                self.Blifesteal_bonus -= 100
            elif num == 19:
                self.Bhero = 19
                self.Bmax_HP += 4700
                self.Bphysical_attack += 200
                self.Bphysical_defense += 450
            elif num == 20:
                self.Bhero = 20
                self.Bmax_HP += 4700
                self.Bphysical_attack += 260
                self.Bphysical_defense += 480
            elif num == 21:
                self.Bhero = 21
                self.Bmax_HP += 3400
                self.Bphysical_attack += 340
                self.Bphysical_defense += 150
            elif num == 22:
                self.Bhero = 22
                self.Bmax_HP += 4300
                self.Bphysical_attack += 310
                self.Bphysical_defense += 300
            elif num == 23:
                self.Bhero = 23
                self.Bmax_HP += 3900
                self.Bphysical_attack += 540
                self.Bphysical_defense += 220
                self.Bcritical_rate -= 100
            elif num == 24:
                self.Bhero = 24
                self.Bmax_HP += 3500
                self.Bphysical_attack += 390
                self.Bphysical_defense += 320
            elif num == 25:
                self.Bhero = 25
                self.Bmax_HP += 5000
                self.Bphysical_attack += 450
                self.Bphysical_defense += 290
            elif num == 26:
                self.Bhero = 26
                self.Bmax_HP += 5200
                self.Bphysical_attack += 320
                self.Bphysical_defense += 440
            elif num == 27:
                self.Bhero = 27
                self.Bmax_HP += 3800
                self.Bphysical_attack += 370
                self.Bphysical_defense += 220
            elif num == 28:
                self.Bhero = 28
                self.Bmax_HP += 4400
                self.Bphysical_attack += 480
                self.Bphysical_defense += 120
            elif num == 29:
                self.Bhero = 29
                self.Bmax_HP += 3200
                self.Bphysical_attack += 360
                self.Bphysical_defense += 240
            elif num == 30:
                self.Bhero = 30
                self.Bmax_HP += 1900
                self.Bphysical_attack += 150
                self.Bphysical_defense += 80
                self.Bguardian_angel += 8
            elif num == 31:
                self.Bhero = 31
                self.Bmax_HP += 3800
                self.Bphysical_attack += 420
                self.Bphysical_defense += 160
            elif num == 32:
                self.Bhero = 32
                self.Bmax_HP += 5000
                self.Bphysical_attack += 330
                self.Bphysical_defense += 200
            elif num == 33:
                self.Bhero = 33
                self.Bmax_HP += 4200
                self.Bphysical_attack += 400
                self.Bphysical_defense += 180
            elif num == 34:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m - 1] = 34
                        self.Bphysical_attack += 110
                        self.Bcritical_rate += 20
                        self.Bcritical_damage += 25
                        break
                    m += 1
            elif num == 35:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 35
                        self.Bphysical_attack += 30
                        self.Bphysical_defense += 360
                        break
                    m += 1
            elif num == 36:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 36
                        self.Bphysical_attack += 95
                        self.Bphysical_penetration_percentage += 30
                        self.Bcritical_rate += 5
                        break
                    m += 1
            elif num == 37:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 37
                        self.Bphysical_attack += 85
                        self.Bmax_HP += 1050
                        self.Bphysical_penetration_random_min += 140
                        self.Bphysical_penetration_random_max += 160
                        break
                    m += 1
            elif num == 38:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 38
                        self.Bphysical_attack += 220
                        self.Bcritical_rate += 5
                        break
                    m += 1
            elif num == 39:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 39
                        self.Bphysical_attack += 100
                        self.Bmax_HP += 500
                        self.Bphysical_lifesteal += 25
                        break
                    m += 1
            elif num == 40:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 40
                        self.Bphysical_attack += 30
                        self.Bmax_HP += 900
                        self.Bphysical_defense += 220
                        self.Bmovement_speed += 500
                        break
                    m += 1
            elif num == 41:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 41
                        self.Bmax_HP += 700
                        self.Bphysical_defense += 180
                        self.Bmovement_speed += 3300
                        break
                    m += 1
            elif num == 42:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 42
                        self.Bphysical_attack += 60
                        self.Bphysical_lifesteal += 10
                        break
                    m += 1
            elif num == 43:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 43
                        self.Bmax_HP += 3000
                        self.Bphysical_defense += 100
                        break
                    m += 1
            elif num == 44:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 44
                        self.Bmax_HP += 1200
                        self.Bphysical_defense += 270
                        break
                    m += 1
            elif num == 45:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 45
                        self.Bmax_HP += 500
                        self.Bphysical_attack += 80
                        self.Bcritical_rate += 20
                        break
                    m += 1
            elif num == 46:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 46
                        self.Bmax_HP += 300
                        break
                    m += 1
            elif num == 47:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 47
                        self.Bmax_HP += 300
                        break
                    m += 1
            elif num == 48:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 48
                        self.Bcritical_rate += 40
                        self.Bcritical_damage += 30
                        break
                    m += 1
            elif num == 49:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 49
                        self.Bmax_HP += 1200
                        self.Bphysical_defense += 240
                        break
                    m += 1
            elif num == 50:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 50
                        self.Bmax_HP += 500
                        self.Bphysical_attack += 100
                        break
                    m += 1
            elif num == 51:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 51
                        self.Bmax_HP += 800
                        self.Bphysical_defense += 250
                        break
                    m += 1
            elif num == 52:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 52
                        self.Bmax_HP += 1600
                        break
                    m += 1
            elif num == 53:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 53
                        self.Bphysical_defense += 360
                        break
                    m += 1
            elif num == 54:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 54
                        self.Bmax_HP += 300
                        break
                    m += 1
            elif num == 55:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 55
                        self.Bmax_HP += 500
                        self.Bphysical_attack += 60
                        self.Bphysical_defense += 120
                        self.Bguardian_angel += 1
                        break
                    m += 1
            elif num == 56:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 56
                        self.Bphysical_penetration_percentage += 15
                        self.Bcritical_rate += 35
                        self.Bcritical_damage += 10
                        break
                    m += 1
            elif num == 57:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 57
                        self.Bmax_HP += 600
                        self.Bphysical_defense += 500
                        break
                    m += 1
            elif num == 58:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 58
                        self.Bmax_HP += 500
                        self.Bphysical_attack += 100
                        self.Bphysical_lifesteal += 15
                        break
                    m += 1
            elif num == 59:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 59
                        self.Bmax_HP += 1000
                        self.Bphysical_defense += 240
                        break
                    m += 1
            elif num == 60:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 60
                        self.Bmax_HP += 1000
                        self.Bphysical_attack += 40
                        break
                    m += 1
            elif num == 61:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 61
                        self.Bmax_HP += 1200
                        self.Bphysical_attack += 120
                        break
                    m += 1
            elif num == 62:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 62
                        self.Bmax_HP += 800
                        self.Bphysical_attack += 60
                        self.Bphysical_defense += 120
                        break
                    m += 1
            elif num == 63:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 63
                        self.Bmax_HP += 1100
                        self.Bphysical_attack += 50
                        self.Bphysical_defense += 100
                        break
                    m += 1
            elif num == 64:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 64
                        self.Bmax_HP += 1500
                        self.Bphysical_defense += 200
                        break
                    m += 1
            elif num == 65:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 65
                        self.Bmax_HP += 1600
                        break
                    m += 1
            elif num == 66:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 66
                        self.Bmax_HP += 500
                        self.Bphysical_attack += 30
                        self.Bphysical_defense += 160
                        break
                    m += 1
            elif num == 67:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 67
                        self.Bmax_HP += 2500
                        self.Bphysical_defense += 950
                        break
                    m += 1
            elif num == 68:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 68
                        self.Bmax_HP += 1500
                        self.Bphysical_defense += 240
                        break
                    m += 1
            elif num == 69:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 69
                        self.Bphysical_attack += 80
                        self.Bsaber += 1
                        break
                    m += 1
            elif num == 70:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 70
                        self.Bphysical_attack += 100
                        self.Bphysical_penetration_random_min += 140
                        self.Bphysical_penetration_random_max += 160
                        self.Bmovement_speed += 800
                        break
                    m += 1
            elif num == 71:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 71
                        self.Bmax_HP += 900
                        self.Bphysical_defense += 250
                        break
                    m += 1
            elif num == 72:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 72
                        self.Bmax_HP += 800
                        self.Bphysical_attack += 50
                        self.Bphysical_defense += 100
                        break
                    m += 1
            elif num == 73:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 73
                        self.Bmax_HP += 1200
                        self.Bphysical_attack += 60
                        break
                    m += 1
            elif num == 74:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 74
                        self.Bmax_HP += 300
                        break
                    m += 1
            elif num == 75:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 75
                        self.Bcritical_rate += 35
                        self.Bcritical_damage += 20
                        self.Bphysical_lifesteal += 20
                        break
                    m += 1
            elif num == 76:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 76
                        self.Bmax_HP += 800
                        self.Bcritical_damage += 150
                        break
                    m += 1
            elif num == 77:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 77
                        self.Bmax_HP += 800
                        self.Bshield += 2000
                        break
                    m += 1
            elif num == 78:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 78
                        self.Bmax_HP += 1100
                        self.Bphysical_defense += 220
                        self.Bmovement_speed += 800
                        break
                    m += 1
            elif num == 79:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 79
                        self.Bmax_HP += 800
                        self.Bphysical_defense += 150
                        self.Bphysical_attack += 50
                        break
                    m += 1
            elif num == 80:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 80
                        self.Bphysical_attack += 300
                        break
                    m += 1
            elif num == 81:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 81
                        self.Bmax_HP += 450
                        self.Bphysical_defense += 180
                        break
                    m += 1
            elif num == 82:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 82
                        self.Bmax_HP += 700
                        self.Bphysical_defense += 180
                        self.Bphysical_penetration_percentage += 20
                        self.Bphysical_penetration_random_min += 50
                        self.Bphysical_penetration_random_max += 100
                        break
                    m += 1
            elif num == 83:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 83
                        self.Bmax_HP += 300
                        self.Bphysical_defense += 200
                        self.Bphysical_lifesteal += 15
                        break
                    m += 1
            elif num == 84:
                m = 1
                for i in self.Bequipment_list:
                    if i == 0:
                        self.Bequipment_list[m-1] = 84
                        self.Bmax_HP += 800
                        self.Bphysical_defense += 220
                        break
                    m += 1
            elif num == 85:
                self.Bphysical_attack += 500
                self.Bmax_HP += 30000
                self.Bphysical_defense += 200
            elif num == 86:
                self.Bphysical_attack += 500
                self.Bmax_HP += 30000
                self.Bphysical_defense += 400
            elif num == 87:
                self.Bphysical_attack += 500
                self.Bmax_HP += 30000
                self.Bphysical_defense += 700
            elif num == 88:
                self.Bphysical_attack += 500
                self.Bmax_HP += 30000
                self.Bphysical_defense += 1000
            elif num == 89:
                self.Bphysical_attack += 500
                self.Bmax_HP += 30000
                self.Bphysical_defense += 1500


        self.sure_equipment_window.destroy()
    def _is_item_ready(self, side, item_id):
        eq_list = self.Aequipment_list if side == "A" else self.Bequipment_list
        cd_list = self.Askillcooldown if side == "A" else self.Bskillcooldown
        for idx, eq in enumerate(eq_list):
            if eq == item_id and cd_list[idx] == 0:
                return True
        return False

    def _set_item_cooldown(self, side, item_id, turns):
        eq_list = self.Aequipment_list if side == "A" else self.Bequipment_list
        cd_list = self.Askillcooldown if side == "A" else self.Bskillcooldown
        for idx, eq in enumerate(eq_list):
            if eq == item_id:
                cd_list[idx] = turns

    def start_pk(self,game):
        if self.battle_started:
            return
        if self.Amax_HP <= 0 or self.Bmax_HP <= 0:
            messagebox.showwarning("提示", "请先为玩家A和玩家B选择英雄或傀儡后再开始战斗")
            return
        self.battle_started = True
        self.choose_equipment_btn.config(state="disabled")
        if hasattr(self, "choose_equipment_window") and self.choose_equipment_window.winfo_exists():
            self.choose_equipment_window.destroy()
        zcxmk.zcxmk1.start_sure(game)
        zcxmk.zcxmk1.game_check(game)
    #狂暴主动技能
    def a83hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 83):
            return
        self.A83layers = self.game_turn + 1
        self.Adamage_bonus += 60
        self._set_item_cooldown("A", 83, 4)
    def b83hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 83):
            return
        self.B83layers = self.game_turn + 1
        self.Bdamage_bonus += 60
        self._set_item_cooldown("B", 83, 4)

    #减抗石主动技能
    def a72hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 72):
            return
        if self.Bphysical_defense >= 500:
            self.Bphysical_defense -= 500
            self.A72layers = self.game_turn + 1
        else:
            self.AHP += 600
        self._set_item_cooldown("A", 72, 4)
    def b72hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 72):
            return
        if self.Aphysical_defense >= 500:
            self.Aphysical_defense -= 500
            self.B72layers = self.game_turn + 1
        else:
            self.BHP += 600
        self._set_item_cooldown("B", 72, 4)

    #疾跑主动技能
    def a65hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 65):
            return
        self.A65layers = self.game_turn + 2
        self.Amovement_speed += 8000
        self._set_item_cooldown("A", 65, 6)
    def b65hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 65):
            return
        self.B65layers = self.game_turn + 2
        self.Bmovement_speed += 8000
        self._set_item_cooldown("B", 65, 6)

    #血手主动技能
    def a60hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 60):
            return
        m = self.AHP * 0.3
        m = round(m)
        self.AHP -= m
        m = self.Amax_HP * 0.4
        m = round(m)
        self.Ashield += m
        self.Aphysical_attack += 80
        self._set_item_cooldown("A", 60, 6)
    def b60hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 60):
            return
        m = self.BHP * 0.3
        m = round(m)
        self.BHP -= m
        m = self.Bmax_HP * 0.4
        m = round(m)
        self.Bshield += m
        self.Bphysical_attack += 80
        self._set_item_cooldown("B", 60, 6)
    #晕眩主动技能
    def a52hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 52):
            return
        if self.Bissuper_armor != 1:
            self.A52layers = self.game_turn + 1
            zcxmk.zcxmk1.apply_speed_cc(self, "B")
            self._set_item_cooldown("A", 52, 6)
    def b52hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 52):
            return
        if self.Aissuper_armor != 1:
            self.B52layers = self.game_turn + 1
            zcxmk.zcxmk1.apply_speed_cc(self, "A")
            self._set_item_cooldown("B", 52, 6)

    #弱化主动技能
    def a51hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 51):
            return
        self.A51layers = self.game_turn + 2
        self.Adamage_reduction += 25
        self._set_item_cooldown("A", 51, 6)
    def b51hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 51):
            return
        self.B51layers = self.game_turn + 2
        self.Bdamage_reduction += 25
        self._set_item_cooldown("B", 51, 6)

    #苍穹主动技能
    def a50hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("A", 50):
            return
        self.A50layers = self.game_turn + 2
        self.Adamage_reduction += 35
        self._set_item_cooldown("A", 50, 6)
    def b50hero_activeskill(self):
        if not self.battle_started or not self._is_item_ready("B", 50):
            return
        self.B50layers = self.game_turn + 2
        self.Bdamage_reduction += 35
        self._set_item_cooldown("B", 50, 6)

    #杨戬主动技能
    def a32hero_activeskill(self):
        if not self.battle_started or self.Ahero != 32 or self.Aherocooldown != 0 or self.A32layers < 10:
            return
        self.A32layers2 = 1
        self.A32layers = 0
        m = self.Amax_HP * 0.1
        m = round(m)
        self.AHP += m
        self.A32layers3 = self.game_turn + 9
        self.Aissuper_armor = 1
        self.Aphysical_penetration_percentage += 25
        self.A32physical_attack = self.Amax_HP / 500 * 50
        self.A32physical_attack = round(self.A32physical_attack)
        self.Aphysical_attack += self.A32physical_attack
        self.A32physical_defense = self.Amax_HP / 500 * 100
        self.A32physical_defense = round(self.A32physical_defense)
        self.Aphysical_defense += self.A32physical_defense
        self.Aherocooldown += 3
        self.Amovement_speed = 0
        self.A_cc_saved_speed = 0
    def b32hero_activeskill(self):
        if not self.battle_started or self.Bhero != 32 or self.Bherocooldown != 0 or self.B32layers < 10:
            return
        self.B32layers2 = 1
        self.B32layers = 0
        m = self.Bmax_HP * 0.1
        m = round(m)
        self.BHP += m
        self.B32layers3 = self.game_turn + 9
        self.Bissuper_armor = 1
        self.Bphysical_penetration_percentage += 25
        self.B32physical_attack = self.Bmax_HP / 500 * 50
        self.B32physical_attack = round(self.B32physical_attack)
        self.Bphysical_attack += self.B32physical_attack
        self.B32physical_defense = self.Bmax_HP / 500 * 100
        self.B32physical_defense = round(self.B32physical_defense)
        self.Bphysical_defense += self.B32physical_defense
        self.Bherocooldown += 3
        self.Bmovement_speed = 0
        self.B_cc_saved_speed = 0

    #百里玄策主动技能
    def a31hero_activeskill(self):
        if not self.battle_started or self.Ahero != 31 or self.Aherocooldown != 0 or self.A31layers != 1:
            return
        self.A31layers = 0
        zcxmk.zcxmk1.apply_speed_cc(self, "B")

        random_penetrate = random.randint(self.Aphysical_penetration_random_min,self.Aphysical_penetration_random_max)
        eff_def = max(0, self.Bphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Bdamage_reduction)
        self.A31damage = self.Aphysical_attack * (1 + self.Adamage_bonus * 0.01) * (1 - eff_def * (1 - self.Aphysical_penetration_percentage * 0.01) / (self.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Bdamage_block
        self.A31damage = max(0, round(self.A31damage))
        self.BHP -= self.A31damage
        self.Aall31damage += self.A31damage
        messagebox.showinfo("伤害",f"{self.A31damage}")

        self.Acritical_rate += 100
        self.Aphysical_penetration_percentage += 35
        self.A31layers4 = self.game_turn + 1
        self.Aherocooldown += 2
    def b31hero_activeskill(self):
        if not self.battle_started or self.Bhero != 31 or self.Bherocooldown != 0 or self.B31layers != 1:
            return
        self.B31layers = 0
        zcxmk.zcxmk1.apply_speed_cc(self, "A")

        random_penetrate = random.randint(self.Bphysical_penetration_random_min, self.Bphysical_penetration_random_max)
        eff_def = max(0, self.Aphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Adamage_reduction)
        self.B31damage = self.Bphysical_attack * (1 + self.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - self.Bphysical_penetration_percentage * 0.01) / (self.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Adamage_block
        self.B31damage = max(0, round(self.B31damage))
        self.AHP -= self.B31damage
        self.Ball31damage += self.B31damage
        messagebox.showinfo("伤害", f"{self.B31damage}")

        self.Bcritical_rate += 100
        self.Bphysical_penetration_percentage += 35
        self.B31layers4 = self.game_turn + 1
        self.Bherocooldown += 2
    #伽罗主动技能
    def a29hero_activeskill(self):
        if not self.battle_started or self.Ahero != 29 or self.Aherocooldown != 0:
            return
        self.Acritical_rate += 100
        self.Adamage_reduction += 30
        self.A29layers2 = self.game_turn + 1
        self.Aherocooldown += 5
    def b29hero_activeskill(self):
        if not self.battle_started or self.Bhero != 29 or self.Bherocooldown != 0:
            return
        self.Bcritical_rate += 100
        self.Bdamage_reduction += 30
        self.B29layers2 = self.game_turn + 1
        self.Bherocooldown += 5
    #老虎主动技能
    def a27hero_activeskill(self):
        if not self.battle_started or self.Ahero != 27 or self.Aherocooldown != 0:
            return
        if self.A27layers == 0:
            self.A27layers = 1
            self.Amovement_speed -= 2000
            self.Aphysical_penetration_percentage -= 10
            self.Aphysical_lifesteal += 20
            self.Adamage_reduction += 20
            self.A27layers3 = 1
        elif self.A27layers == 1:
            self.A27layers = 0
            self.Amovement_speed += 2000
            self.Aphysical_penetration_percentage += 10
            self.Aphysical_lifesteal -= 20
            self.Adamage_reduction -= 20
            self.A27layers3 = 1
        self.Aherocooldown += 3
    def b27hero_activeskill(self):
        if not self.battle_started or self.Bhero != 27 or self.Bherocooldown != 0:
            return
        if self.B27layers == 0:
            self.B27layers = 1
            self.Bmovement_speed -= 2000
            self.Bphysical_penetration_percentage -= 10
            self.Bphysical_lifesteal += 20
            self.Bdamage_reduction += 20
            self.B27layers3 = 1
        elif self.B27layers == 1:
            self.B27layers = 0
            self.Bmovement_speed += 2000
            self.Bphysical_penetration_percentage += 10
            self.Bphysical_lifesteal -= 20
            self.Bdamage_reduction -= 20
            self.B27layers3 = 1
        self.Bherocooldown += 3

    #达摩主动技能
    def a25hero_activeskill(self):
        if not self.battle_started or self.Ahero != 25 or self.Aherocooldown != 0:
            return
        random_penetrate = random.randint(self.Aphysical_penetration_random_min, self.Aphysical_penetration_random_max)
        eff_def = max(0, self.Bphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Bdamage_reduction)
        self.A25damage2 = self.Ashield * (1 + self.Adamage_bonus * 0.01) * (1 - eff_def * (1 - self.Aphysical_penetration_percentage * 0.01) / (self.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Bdamage_block
        self.A25damage2 = max(0, round(self.A25damage2))
        self.Aherocooldown += 4
        self.BHP -= self.A25damage2
        self.Ashield = 0
        messagebox.showinfo("信息",f"伤害:{self.A25damage2}")
    def b25hero_activeskill(self):
        if not self.battle_started or self.Bhero != 25 or self.Bherocooldown != 0:
            return
        random_penetrate = random.randint(self.Bphysical_penetration_random_min, self.Bphysical_penetration_random_max)
        eff_def = max(0, self.Aphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Adamage_reduction)
        self.B25damage2 = self.Bshield * (1 + self.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - self.Bphysical_penetration_percentage * 0.01) / (self.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Adamage_block
        self.B25damage2 = max(0, round(self.B25damage2))
        self.Bherocooldown += 4
        self.AHP -= self.B25damage2
        self.Bshield = 0
        messagebox.showinfo("信息",f"伤害:{self.B25damage2}")
    #百里守约主动技能
    def a23hero_activeskill(self):
        if not self.battle_started or self.Ahero != 23 or self.Aherocooldown != 0:
            return
        self.game_turn += 1
        random_penetrate = random.randint(self.Aphysical_penetration_random_min,self.Aphysical_penetration_random_max)
        eff_def = max(0, self.Bphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Bdamage_reduction)
        self.A23damage = self.Aphysical_attack * 1.95 * (1 + self.Adamage_bonus * 0.01) * (1 - eff_def * (1 - self.Aphysical_penetration_percentage * 0.01) / (self.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Bdamage_block
        self.A23damage = max(0, round(self.A23damage))
        self.Aall23damage += self.A23damage
        self.Aherocooldown += 5
        if self.Bshield == 0:
            self.BHP -= self.A23damage
        elif self.A23damage >= self.Bshield:
            self.BHP -= self.A23damage - self.Bshield
            self.Bshield = 0
        elif self.A23damage <= self.Bshield:
            self.Bshield -= self.A23damage
        messagebox.showinfo("信息",f"伤害:{self.A23damage}")
    def b23hero_activeskill(self):
        if not self.battle_started or self.Bhero != 23 or self.Bherocooldown != 0:
            return
        self.game_turn += 1
        random_penetrate = random.randint(self.Bphysical_penetration_random_min,self.Bphysical_penetration_random_max)
        eff_def = max(0, self.Aphysical_defense - random_penetrate)
        eff_dr = zcxmk.zcxmk1.effective_dr(self.Adamage_reduction)
        self.B23damage = self.Bphysical_attack * 1.95 * (1 + self.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - self.Bphysical_penetration_percentage * 0.01) / (self.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - self.Adamage_block
        self.B23damage = max(0, round(self.B23damage))
        self.Ball23damage += self.B23damage
        self.Bherocooldown += 5
        if self.Ashield == 0:
            self.AHP -= self.B23damage
        elif self.B23damage >= self.Ashield:
            self.AHP -= self.B23damage - self.Ashield
            self.Ashield = 0
        elif self.B23damage <= self.Ashield:
            self.Ashield -= self.B23damage
        messagebox.showinfo("信息",f"伤害:{self.B23damage}")

    #元歌主动技能
    def a17hero_activeskill(self):
        if not self.battle_started or self.Ahero != 17 or self.Aherocooldown != 0:
            return
        if self.Ashield > 0:
            m = self.Ashield
            self.Ashield = self.AHP
            self.AHP = m
            self.Aherocooldown += 3
    def b17hero_activeskill(self):
        if not self.battle_started or self.Bhero != 17 or self.Bherocooldown != 0:
            return
        if self.Bshield > 0:
            m = self.Bshield
            self.Bshield = self.BHP
            self.BHP = m
            self.Bherocooldown += 3

    #司空震主动技能
    def a22hero_activeskill(self):
        if not self.battle_started or self.Ahero != 22 or self.Aherocooldown != 0 or self.A22big > 0:
            return
        self.A22big = self.game_turn + 12
        self.A22def_drop = max(0, self.Aphysical_defense - 1)
        self.Aphysical_defense -= self.A22def_drop
        self.Aherocooldown += 999
        self.Ashield += self.Amax_HP - self.AHP
        self.A22layers = 3
        self.BHP -= 100
    def b22hero_activeskill(self):
        if not self.battle_started or self.Bhero != 22 or self.Bherocooldown != 0 or self.B22big > 0:
            return
        self.B22big = self.game_turn + 12
        self.B22def_drop = max(0, self.Bphysical_defense - 1)
        self.Bphysical_defense -= self.B22def_drop
        self.Bherocooldown += 999
        self.Bshield += self.Bmax_HP - self.BHP
        self.B22layers = 3
        self.AHP -= 100

    # 花木兰主动技能
    def a10hero_activeskill(self):
        if not self.battle_started or self.Ahero != 10 or self.Aherocooldown != 0:
            return
        if self.A10form == 0:
            self.A10form = 1
            self.AHP += 300
            self.BHP -= 50
            self.Aherocooldown = 3
            zcxmk.zcxmk1.ahero10_passive(self, self.A10form, self.A10old_form)
            if self.A10light_layers < 3:
                self.A10light_layers += 1
            if self.A10light_layers >= 3:
                self.A10light_layers = 0
                zcxmk.zcxmk1.b_slice(self)
                print("触发沉默，这里写沉默效果")
            if self.A10form == 1:
                if self.A10heavy_layers < 2:
                    self.A10heavy_layers += 1
                zcxmk.zcxmk1.ahero10_passive1(self, self.A10heavy_layers, self.A10oldheavy_layers, self.A10form,self.A10old_form)
            else:
                self.A10heavy_layers = 0
                zcxmk.zcxmk1.ahero10_passive1(self, self.A10heavy_layers, self.A10oldheavy_layers, self.A10form,self.A10old_form)

        elif self.A10form == 1:
            self.A10form = 0
            self.AHP += 300
            self.BHP -= 50
            self.Aherocooldown = 3
            zcxmk.zcxmk1.ahero10_passive(self, self.A10form, self.A10old_form)
            if self.A10light_layers < 3:
                self.A10light_layers += 1
            if self.A10light_layers >= 3:
                self.A10light_layers = 0
                zcxmk.zcxmk1.b_slice(self)
            if self.A10form == 1:
                if self.A10heavy_layers < 2:
                    self.A10heavy_layers += 1
                    zcxmk.zcxmk1.ahero10_passive1(self, self.A10heavy_layers, self.A10oldheavy_layers, self.A10form,self.A10old_form)
            else:
                self.A10heavy_layers = 0
                zcxmk.zcxmk1.ahero10_passive1(self, self.A10heavy_layers, self.A10oldheavy_layers, self.A10form,self.A10old_form)

    def b10hero_activeskill(self):
        if not self.battle_started or self.Bhero != 10 or self.Bherocooldown != 0:
            return
        if self.B10form == 0:
            self.B10form = 1
            self.BHP += 300
            self.AHP -= 50
            self.Bherocooldown = 3
            zcxmk.zcxmk1.bhero10_passive(self, self.B10form, self.B10old_form)
            if self.B10light_layers < 3:
                self.B10light_layers += 1
            if self.B10light_layers >= 3:
                self.B10light_layers = 0
                zcxmk.zcxmk1.a_slice(self)
            if self.B10form == 1:
                if self.B10heavy_layers < 2:
                    self.B10heavy_layers += 1
                    zcxmk.zcxmk1.bhero10_passive1(self, self.B10heavy_layers, self.B10oldheavy_layers, self.B10form,
                                                      self.B10old_form)
            else:
                self.B10heavy_layers = 0
                zcxmk.zcxmk1.bhero10_passive1(self, self.B10heavy_layers, self.B10oldheavy_layers, self.B10form,
                                                  self.B10old_form)

        elif self.B10form == 1:
            self.B10form = 0
            self.BHP += 300
            self.AHP -= 50
            self.Bherocooldown = 3
            zcxmk.zcxmk1.bhero10_passive(self, self.B10form, self.B10old_form)
            if self.B10light_layers < 3:
                self.B10light_layers += 1
            if self.B10light_layers >= 3:
                self.B10light_layers = 0
                zcxmk.zcxmk1.a_slice(self)
            if self.B10form == 1:
                if self.B10heavy_layers < 2:
                    self.B10heavy_layers += 1
                    zcxmk.zcxmk1.bhero10_passive1(self, self.B10heavy_layers, self.B10oldheavy_layers, self.B10form,self.B10old_form)
            else:
                self.B10heavy_layers = 0
                zcxmk.zcxmk1.bhero10_passive1(self, self.B10heavy_layers, self.B10oldheavy_layers, self.B10form,self.B10old_form)

    # 孙尚香主动技能
    def a11hero_activeskill(self):
        if not self.battle_started or self.Ahero != 11 or self.Aherocooldown != 0:
            return
        m = self.Bphysical_defense * 0.18
        m = round(m)
        self.Bphysical_defense -= m
        m = self.Bmovement_speed * 0.08
        m = round(m)
        self.Bmovement_speed -= m
        m = self.Amovement_speed * 0.05
        m = round(m)
        self.Amovement_speed += m
        m = self.Amax_HP * 0.12
        m = round(m)
        self.AHP += m
        self.Aherocooldown = 5

    def b11hero_activeskill(self):
        if not self.battle_started or self.Bhero != 11 or self.Bherocooldown != 0:
            return
        m = self.Aphysical_defense * 0.18
        m = round(m)
        self.Aphysical_defense -= m
        m = self.Amovement_speed * 0.08
        m = round(m)
        self.Amovement_speed -= m
        m = self.Bmovement_speed * 0.05
        m = round(m)
        self.Bmovement_speed += m
        m = self.Bmax_HP * 0.12
        m = round(m)
        self.BHP += m
        self.Bherocooldown = 5




    def main(self):
        print("cs")




if __name__ == "__main__":
    root = tk.Tk()
    a = game_main(root)
    root.mainloop()
    