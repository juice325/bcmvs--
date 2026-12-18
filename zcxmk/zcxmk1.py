from __future__ import annotations
from typing import TYPE_CHECKING
import math
import random
import tkinter as tk
from tkinter import messagebox
import winsound

if TYPE_CHECKING:
    from bcmmain import game_main


def effective_dr(dr):
    """返回钳位到 0~90 的有效免伤百分比，不原地改写累加字段。"""
    return min(90, max(0, dr))


def apply_speed_cc(game: game_main, target_side: str):
    """锁定目标移速为 0；若已在控制锁定中则保留原始快照，避免覆盖成 0。"""
    if target_side == "A":
        if game.A_cc_locked == 0:
            game.A_cc_locked = 1
            game.A_cc_saved_speed = game.Amovement_speed
            game.Amovement_speed = 0
    else:
        if game.B_cc_locked == 0:
            game.B_cc_locked = 1
            game.B_cc_saved_speed = game.Bmovement_speed
            game.Bmovement_speed = 0


def release_speed_cc(game: game_main, target_side: str):
    """仅当目标身上所有置零型控制全部结束时，才累加归还原移速。"""
    if target_side == "A":
        still_cc = (
            (game.B52layers > 0 and game.B52layers > game.game_turn)
            or game.Aslice > 0
            or game.B31layers == 1
            or (game.B31layers4 > 0 and game.B31layers4 > game.game_turn)
        )
        if not still_cc and game.A_cc_locked == 1:
            game.Amovement_speed += game.A_cc_saved_speed
            game.A_cc_saved_speed = 0
            game.A_cc_locked = 0
    else:
        still_cc = (
            (game.A52layers > 0 and game.A52layers > game.game_turn)
            or game.Bslice > 0
            or game.A31layers == 1
            or (game.A31layers4 > 0 and game.A31layers4 > game.game_turn)
        )
        if not still_cc and game.B_cc_locked == 1:
            game.Bmovement_speed += game.B_cc_saved_speed
            game.B_cc_saved_speed = 0
            game.B_cc_locked = 0


def settle_yao_star(game: game_main):
    """结算双方曜星削（15% 向上取整，保证残余 1~3 点也能清零）。"""
    if game.Ahero == 33 and game.A33layers > 0:
        m = math.ceil(game.A33layers * 0.15)
        game.A33layers -= m
        if game.Ashield == 0:
            game.AHP -= m
        elif m >= game.Ashield:
            game.AHP -= m - game.Ashield
            game.Ashield = 0
        else:
            game.Ashield -= m
    if game.Bhero == 33 and game.B33layers > 0:
        m = math.ceil(game.B33layers * 0.15)
        game.B33layers -= m
        if game.Bshield == 0:
            game.BHP -= m
        elif m >= game.Bshield:
            game.BHP -= m - game.Bshield
            game.Bshield = 0
        else:
            game.Bshield -= m


#攻击方
#伤害加成

#防御方
#物理防御
#免伤
#格挡

def start_sure(game:game_main):
    # 检测碎盾皿是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 84:
            game.A84 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 84:
            game.B84 = 1
        m += 1
    # 检测回血之心是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 81:
            game.A81 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 81:
            game.B81 = 1
        m += 1
    # 检测回响之杖是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 79:
            game.A79 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 79:
            game.B79 = 1
        m += 1
    # 检测肉野刀是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 78:
            game.A78 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 78:
            game.B78 = 1
        m += 1
    # 检测反噬是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 73:
            game.A73 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 73:
            game.B73 = 1
        m += 1
    # 检测因果报应是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 71:
            game.A71 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 71:
            game.B71 = 1
        m += 1
    #检测野刀是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 70:
            game.A70 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 70:
            game.B70 = 1
        m += 1
    # 检测反击荣耀是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 68:
            game.A68 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 68:
            game.B68 = 1
        m += 1
    # 检测龙鳞甲是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 67:
            game.A67 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 67:
            game.B67 = 1
        m += 1
    # 检测护手是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 66:
            game.A66 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 66:
            game.B66 = 1
        m += 1
    # 检测野区精灵是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 64:
            game.A64 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 64:
            game.B64 = 1
        m += 1
    # 检测破盾晶石是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 63:
            game.A63 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 63:
            game.B63 = 1
        m += 1
    # 检测凝冰之息是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 62:
            game.A62 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 62:
            game.B62 = 1
        m += 1
    # 检测烈火刃是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 61:
            game.A61 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 61:
            game.B61 = 1
        m += 1
    # 检测血手是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 60:
            game.A60 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 60:
            game.B60 = 1
        m += 1
    # 检测红莲斗篷是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 59:
            game.A59 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 59:
            game.B59 = 1
        m += 1
    # 检测制裁之刃是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 58:
            game.A58 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 58:
            game.B58 = 1
        m += 1
    # 检测守卫之灵是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 57:
            game.A57 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 57:
            game.B57 = 1
        m += 1
    # 检测绝望护盾是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 55:
            game.A55 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 55:
            game.B55 = 1
        m += 1
    # 检测极寒风暴是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 53:
            game.A53 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 53:
            game.B53 = 1
        m += 1
    # 检测不死鸟之眼是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 49:
            game.A49 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 49:
            game.B49 = 1
        m += 1
    # 检测血地攻杀是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 46:
            game.A46 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 46:
            game.B46 = 1
        m += 1
    # 检测宗师之力是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 45:
            game.A45 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 45:
            game.B45 = 1
        m += 1
    # 检测不祥征兆是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 44:
            game.A44 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 44:
            game.B44 = 1
        m += 1
    # 检测霸者重装是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 43:
            game.A43 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 43:
            game.B43 = 1
        m += 1
    # 检测末世是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 42:
            game.A42 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 42:
            game.B42 = 1
        m += 1
    #检测暴烈是否装备
    m = 0
    for i in game.Aequipment_list:
        if i == 40:
            game.A40 = 1
        m += 1
    m = 0
    for i in game.Bequipment_list:
        if i == 40:
            game.B40 = 1
        m += 1

    if game.Ahero == 19:
        game.Amax_HP += game.Aphysical_defense * 4
    if game.Bhero == 19:
        game.Bmax_HP += game.Bphysical_defense * 4
    game.AHP = game.Amax_HP
    game.BHP = game.Bmax_HP
    if game.A66 == 1:
        game.A66oldHP = game.Amax_HP
    if game.B66 == 1:
        game.B66oldHP = game.Bmax_HP
    game.vs_start_btn.place(x=1000,y=1000)
    if game.Ahero == 10:
        game.Amovement_speed += 2000
    if game.Bhero == 10:
        game.Bmovement_speed += 2000
    if game.Ahero == 27:
        game.Amovement_speed += 2000
        game.Aphysical_penetration_percentage += 10
    if game.Bhero == 27:
        game.Bmovement_speed += 2000
        game.Bphysical_penetration_percentage += 10
    if game.Ahero == 13:
        game.A13oldHP = game.AHP
    if game.Bhero == 13:
        game.B13oldHP = game.BHP
    if game.A68 == 1:
        game.A68layers = 0
    if game.B68 == 1:
        game.B68layers = 0

"""A攻击"""
def aattack(attack1:game_main):
    if not attack1.battle_started or attack1.Amax_HP <= 0 or attack1.Bmax_HP <= 0:
        messagebox.showwarning("提示", "请先选择英雄并点击“开始战斗”")
        return
    attack1.Adamage = 0
    attack1.Alifesteal = 0
    attack1.A61damage = 0
    attack1.A60damage = 0
    attack1.A59damage = 0
    attack1.A45damage = 0
    attack1.A42damage = 0
    attack1.B35damage = 0
    attack1.A29damage = 0
    attack1.A28damage = 0
    attack1.A27damage = 0
    attack1.A25damage = 0
    attack1.A21damage = 0
    attack1.A15damage = 0
    attack1.A8damage = 0
    attack1.A6damage = 0
    attack1.A2damage = 0
    m = random.randint(1, 10000)
    enemy = (attack1.Bmovement_speed * (1 + attack1.Bmovement_speed_bonus*0.01) - (attack1.Amovement_speed * (1 + attack1.Amovement_speed_bonus * 0.01) + attack1.Amovement_speed_value)) * (1 - (attack1.Amovement_speed_reduction*0.01))
    enemy = round(enemy,0)
    #计算随机穿透值
    random_penetrate = random.randint(attack1.Aphysical_penetration_random_min,attack1.Aphysical_penetration_random_max)
    if m >= enemy:
        #主伤害
        #计算暴击随机值
        m = random.randint(1,100)
        eff_def = max(0, attack1.Bphysical_defense - random_penetrate)
        eff_dr = effective_dr(attack1.Bdamage_reduction)
        eff_crit_red = max(0, 1 - attack1.Bcritical_reduction * 0.01)
        if attack1.Acritical_rate >= m:
            winsound.PlaySound(attack1.sound_path2, winsound.SND_FILENAME | winsound.SND_ASYNC)
            if attack1.Aistrue_damage != 1:
                attack1.Adamage = (attack1.Aphysical_attack * (1 + (1 + attack1.Acritical_damage * 0.01)) * (1 + attack1.Adamage_bonus * 0.01)) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) * eff_crit_red - attack1.Bdamage_block
            else:
                attack1.Adamage = (attack1.Aphysical_attack * (1 + (1 + attack1.Acritical_damage * 0.01)) * (1 + attack1.Adamage_bonus * 0.01)) * (1 - eff_dr * 0.01) * eff_crit_red - attack1.Bdamage_block
            if attack1.Ahero == 29:
                attack1.AHP += 300
                m = attack1.Bmovement_speed * 0.35
                m = round(m)
                attack1.Bmovement_speed -= m
        else:
            winsound.PlaySound(attack1.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
            if attack1.Aistrue_damage != 1:
                attack1.Adamage = (attack1.Aphysical_attack * (1 + attack1.Adamage_bonus * 0.01)) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            else:
                attack1.Adamage = (attack1.Aphysical_attack * (1 + attack1.Adamage_bonus * 0.01)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
        attack1.Adamage = max(0, round(attack1.Adamage))

        if attack1.Bhero == 33:
            attack1.B33layers += attack1.Adamage
        elif attack1.Aistrue_damage != 1:
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.Adamage
            elif attack1.Adamage >= attack1.Bshield:
                attack1.BHP -= attack1.Adamage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.Adamage <= attack1.Bshield:
                attack1.Bshield -= attack1.Adamage
        elif attack1.Aistrue_damage == 1:
            attack1.BHP -= attack1.Adamage
        #计算吸血
        m = attack1.Adamage * attack1.Aphysical_lifesteal * 0.01 * (1 + attack1.Alifesteal_bonus * 0.01) * (1 - attack1.Bheal_suppression * 0.01)
        m = round(m)
        attack1.Alifesteal = m
        attack1.AHP += attack1.Alifesteal
        #烈火增伤
        if attack1.A61 == 1:
            enemy = (attack1.Bmovement_speed * (1 + attack1.Bmovement_speed_bonus * 0.01) - (attack1.Amovement_speed * (1 + attack1.Amovement_speed_bonus * 0.01) + attack1.Amovement_speed_value)) * (1 - (attack1.Amovement_speed_reduction * 0.01))
            enemy = round(enemy, 0)
            attack1.A61hit = 0
            for i in range(3):
                m = random.randint(1, 10000)
                if m >= enemy:
                    attack1.A61hit += 1
            attack1.A61damage = (attack1.Bmax_HP - attack1.BHP) * 0.08 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            attack1.A61damage = max(0, round(attack1.A61damage)) * attack1.A61hit
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A61damage
            elif attack1.A61damage >= attack1.Bshield:
                attack1.BHP -= attack1.A61damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A61damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A61damage
        #血手增伤
        if attack1.A60 == 1:
            m = attack1.Amax_HP * 0.06 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            m = max(0, round(m))
            attack1.A60damage = m
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A60damage
            elif attack1.A60damage >= attack1.Bshield:
                attack1.BHP -= attack1.A60damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A60damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A60damage
        #宗师增伤
        if attack1.A45 == 1:
            if attack1.A45layers == 1:
                m = attack1.Aphysical_attack * 0.8 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                m = max(0, round(m))
                attack1.A45damage = m
                if attack1.Bshield == 0:
                    attack1.BHP -= attack1.A45damage
                elif attack1.A45damage >= attack1.Bshield:
                    attack1.BHP -= attack1.A45damage - attack1.Bshield
                    attack1.Bshield = 0
                elif attack1.A45damage <= attack1.Bshield:
                    attack1.Bshield -= attack1.A45damage
        #红莲增伤
        if attack1.A59 == 1:
            m = (175 + attack1.AHP * 0.08) * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            m = max(0, round(m))
            attack1.A59damage = m
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A59damage
            elif attack1.A59damage >= attack1.Bshield:
                attack1.BHP -= attack1.A59damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A59damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A59damage
        #末世增伤
        if attack1.A42 == 1:
            m = attack1.BHP * 0.15 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            m = max(0, round(m))
            attack1.A42damage = m
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A42damage
            elif attack1.A42damage >= attack1.Bshield:
                attack1.BHP -= attack1.A42damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A42damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A42damage
        #反甲反伤
        m = 0
        for i in attack1.Bequipment_list:
            if i == 35:
                m = attack1.Adamage * 0.35 * (1 - effective_dr(attack1.Adamage_reduction) * 0.01) - attack1.Adamage_block
                m = max(0, round(m))
                attack1.B35damage = m
                attack1.AHP -= attack1.B35damage
            m += 1
        #杨戬增伤
        if attack1.Ahero == 32:
            if attack1.A32layers2 == 1:
                attack1.BHP -= 100
                attack1.AHP += 200
        #伽罗增伤
        if attack1.Ahero == 29:
            attack1.A29damage = attack1.Bshield * 0.4 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            attack1.A29damage = max(0, round(attack1.A29damage))
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A29damage
            elif attack1.A29damage >= attack1.Bshield:
                attack1.BHP -= attack1.A29damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A29damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A29damage
        #橘子增伤
        if attack1.Ahero == 28:
            if attack1.A28layers == 1:
                m = attack1.Aphysical_defense * 0.7
                m = round(m)
                attack1.Ashield += m
            if attack1.A28layers == 2:
                attack1.A28damage = attack1.Aphysical_attack * (1 + (attack1.Amax_HP - attack1.AHP) / attack1.Amax_HP) * (1 + (attack1.Bmax_HP - attack1.BHP) / attack1.Bmax_HP) * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A28damage = max(0, round(attack1.A28damage))
                if attack1.Bshield == 0:
                    attack1.BHP -= attack1.A28damage
                elif attack1.A28damage >= attack1.Bshield:
                    attack1.BHP -= attack1.A28damage - attack1.Bshield
                    attack1.Bshield = 0
                elif attack1.A28damage <= attack1.Bshield:
                    attack1.Bshield -= attack1.A28damage
                attack1.A28layers = 0
            if attack1.A28layers == 3:
                attack1.Adamage_bonus += 5
                attack1.Aphysical_penetration_percentage += 4
        #老虎增伤
        if attack1.Ahero == 27:
            if attack1.A27layers3 == 1:
                attack1.A27layers3 = 0
                attack1.A27damage = attack1.Aphysical_attack * 1.5 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A27damage = max(0, round(attack1.A27damage))
                if attack1.Bshield == 0:
                    attack1.BHP -= attack1.A27damage
                elif attack1.A27damage >= attack1.Bshield:
                    attack1.BHP -= attack1.A27damage - attack1.Bshield
                    attack1.Bshield = 0
                elif attack1.A27damage <= attack1.Bshield:
                    attack1.Bshield -= attack1.A27damage
        #达摩增伤
        if attack1.Ahero == 25:
            if attack1.A25layers == 1:
                attack1.A25damage = attack1.Aphysical_attack * 1.2 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A25damage = max(0, round(attack1.A25damage))
                attack1.BHP -= attack1.A25damage
                attack1.A25layers = 0
                attack1.Aphysical_defense -= 450
                attack1.Aphysical_penetration_percentage -= 25
                attack1.AHP += 300
        #虞姬增伤
        if attack1.Ahero == 21:
            if attack1.A21layers == 1:
                attack1.A21layers = 0
                attack1.A21damage = (attack1.Aphysical_attack + (attack1.Bmax_HP - attack1.BHP) * 0.87) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A21damage = max(0, round(attack1.A21damage))
                if attack1.Bshield == 0:
                    attack1.BHP -= attack1.A21damage
                elif attack1.A21damage >= attack1.Bshield:
                    attack1.BHP -= attack1.A21damage - attack1.Bshield
                    attack1.Bshield = 0
                elif attack1.A21damage <= attack1.Bshield:
                    attack1.Bshield -= attack1.A21damage
                attack1.Adamage_bonus += 30
                attack1.Adamage_reduction -= 70
        #诸葛增伤
        if attack1.Ahero == 15:
            if attack1.A15layers >= 4:
                attack1.A15layers -= 4
                attack1.A15damage = attack1.Aphysical_attack * (1 + ((attack1.Bmax_HP - attack1.BHP) / attack1.Bmax_HP) * 5) * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A15damage = max(0, round(attack1.A15damage))
                if attack1.Bshield == 0:
                    attack1.BHP -= attack1.A15damage
                elif attack1.A15damage >= attack1.Bshield:
                    attack1.BHP -= attack1.A15damage - attack1.Bshield
                    attack1.Bshield = 0
                elif attack1.A15damage <= attack1.Bshield:
                    attack1.Bshield -= attack1.A15damage
        #马可增伤
        if attack1.Ahero == 8:
            if attack1.A8layers == 3:
                attack1.A8damage = attack1.Aphysical_attack * 0.8 * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
                attack1.A8damage = max(0, round(attack1.A8damage))
            else:
                attack1.A8layers += 1
            attack1.BHP -= attack1.A8damage

        #鲁班增伤
        if attack1.Ahero == 6:
            enemy = (attack1.Bmovement_speed * (1 + attack1.Bmovement_speed_bonus * 0.01) - (attack1.Amovement_speed * (1 + attack1.Amovement_speed_bonus * 0.01) + attack1.Amovement_speed_value)) * (1 - (attack1.Amovement_speed_reduction * 0.01))
            enemy = round(enemy, 0)
            attack1.A6hit = 0
            for i in range(3):
                m = random.randint(1, 10000)
                if m >= enemy:
                    attack1.A6hit += 1
            attack1.A6damage = attack1.Bmax_HP * (0.06 + (attack1.Aphysical_attack / 100) * 0.01) * (1 + attack1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            attack1.A6damage = max(0, round(attack1.A6damage)) * attack1.A6hit
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A6damage
            elif attack1.A6damage >= attack1.Bshield:
                attack1.BHP -= attack1.A6damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A6damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A6damage
        #马超增伤
        if attack1.A2gun >= 1:
            attack1.A2damage = ((attack1.Amovement_speed * (1 + attack1.Amovement_speed_bonus * 0.01) - attack1.Bmovement_speed_value) * 0.15 * (1 + attack1.Adamage_bonus * 0.01)) * (1 - eff_def * (1 - attack1.Aphysical_penetration_percentage * 0.01) / (attack1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack1.Bdamage_block
            attack1.A2damage = max(0, round(attack1.A2damage,0))
            attack1.A2heal = 200 + attack1.Aphysical_attack * 0.1
            attack1.A2heal = round(attack1.A2heal,0)
            if attack1.Bshield == 0:
                attack1.BHP -= attack1.A2damage
            elif attack1.A2damage >= attack1.Bshield:
                attack1.BHP -= attack1.A2damage - attack1.Bshield
                attack1.Bshield = 0
            elif attack1.A2damage <= attack1.Bshield:
                attack1.Bshield -= attack1.A2damage
            attack1.AHP += attack1.A2heal
            attack1.A2gun -= 1
        #碎盾皿被动
        if attack1.B84 == 1:
            if attack1.Bshield == 0 and attack1.B84oldshield == 1:
                attack1.BHP += 300
                attack1.Bmovement_speed += 150
                attack1.Bdamage_bonus += 5
                attack1.B84oldshield = 0
            elif attack1.Bshield > 0:
                attack1.B84oldshield = 1
        #回响之杖被动
        if attack1.A79 == 1:
            if attack1.A79layers == -1:
                attack1.A79layers = attack1.game_turn + 3
        #肉野刀被动
        if attack1.A78 == 1:
            attack1.AHP += 200
        #反噬被动
        if attack1.B73layers == 1:
            attack1.B73layers = 0
            m = attack1.Amovement_speed * 0.15
            m = round(m)
            attack1.Amovement_speed -= m
        #因果报应被动
        if attack1.B71 == 1:
            m = attack1.Adamage * 0.07
            m = round(m)
            attack1.Bphysical_attack += m
            attack1.Bshield += m
        #龙鳞甲被动
        if attack1.B67 == 1:
            if attack1.Bphysical_defense >= 1:
                attack1.Bphysical_defense -= 80
                if attack1.Bphysical_defense < 0:
                    attack1.Bphysical_defense = 0
            attack1.Bmovement_speed += 250

        #护手被动
        if attack1.B66 == 1:
            if attack1.B66oldHP > attack1.BHP:
                m = (attack1.B66oldHP - attack1.BHP) * 0.8
                m = round(m)
                attack1.Bshield += m
                attack1.Ball66damage += m
                attack1.B66oldHP = attack1.BHP
            else:
                attack1.B66oldHP = attack1.BHP
        #疾跑被动
        if attack1.B65 == 1:
            attack1.Bmovement_speed += 120
        #破盾晶石被动
        if attack1.A63 == 1:
            m = attack1.Bshield * 0.3
            m = round(m)
            attack1.Aall63damage += m
            attack1.Bshield -= m
            attack1.Amax_HP += 150
            attack1.AHP += 150
        #凝冰之息被动
        if attack1.A62 == 1:
            m = attack1.Bmovement_speed * 0.12
            m = round(m)
            attack1.Bmovement_speed -= m
            attack1.Amovement_speed_value += 40
        #红莲斗篷被动
        if attack1.A59 == 1:
            attack1.Aheal_suppression += 1
        #制裁之刃被动
        if attack1.A58 == 1:
            attack1.Aheal_suppression += 2
        #守卫之灵被动
        if attack1.B57 == 1:
            m = attack1.Bphysical_defense * 0.2
            m = round(m)
            attack1.Ball57damage += m
            attack1.Bshield += m
        #绝望护盾被动
        if attack1.A55 == 1:
            m = attack1.Adamage * 0.3
            m = round(m)
            attack1.Aall55damage += m
            attack1.Ashield += m
        #极寒被动
        if attack1.B53 == 1:
            if attack1.B53layers < 3:
                attack1.B53layers += 1
        #苍穹被动
        if attack1.A50 == 1:
            attack1.Bmovement_speed -= 250
        #宗师之力被动
        if attack1.A45layers == 1:
            if attack1.A45layers == 1:
                attack1.A45layers = 0
                attack1.Amovement_speed_bonus -= 12
        #不祥征兆被动
        if attack1.B44layers == 1:
            if attack1.B44layers == 1:
                attack1.B44layers = 0
                attack1.Amovement_speed -= 600
                attack1.Bdamage_reduction -= 15
        #暴烈被动
        if attack1.B40 == 1:
            if attack1.B40layers < 5:
                attack1.B40layers += 2
                if attack1.B40layers > 5:
                    attack1.B40layers = 5
        if attack1.A40 == 1:
            if attack1.A40layers >= 1:
                attack1.A40layers -= 1
        #杨戬被动
        if attack1.Bhero == 32:
            if attack1.B32layers < 10:
                attack1.B32layers += 1
        #百里玄策被动
        if attack1.Ahero == 31:
            if attack1.A31layers == 0:
                m = random.randint(1,100)
                if attack1.A31layers2 >= m:
                    attack1.A31layers = 1
                    attack1.A31layers2 = 50
                    apply_speed_cc(attack1, "B")
                else:
                    attack1.Ashield += attack1.Aphysical_attack
                    attack1.A31layers2 += 10
        #老虎被动
        if attack1.Ahero == 27:
            if attack1.A27layers == 0:
                if attack1.A27layers2 == 1:
                    attack1.AHP += 500
                    attack1.Adamage_bonus += 10
                    attack1.A27layers2 = 0
                if attack1.A27layers2 == 2:
                    attack1.AHP += 200
                    attack1.Adamage_bonus += 20
                    attack1.A27layers2 = 0
            if attack1.A27layers == 1:
                if attack1.A27layers2 == 1:
                    attack1.Ashield += attack1.Aphysical_defense
                    attack1.A27layers2 = 0
                if attack1.A27layers2 == 2:
                    attack1.Aphysical_defense += 400
                    attack1.Amovement_speed_reduction += 5
                    attack1.A27layers2 = 0
        #白起被动
        if attack1.Ahero == 26:
            if attack1.A26layers < 10:
                attack1.A26layers += 2
                if attack1.A26layers > 10:
                    attack1.A26layers = 10
        if attack1.Bhero == 26:
            if attack1.B26layers < 10:
                attack1.B26layers += 2
                if attack1.B26layers > 10:
                    attack1.B26layers = 10
        #公孙离被动
        if attack1.Ahero == 24:
            attack1.A24layers2 += 1
            attack1.Amovement_speed_value += 300
        #百里守约被动
        if attack1.Ahero == 23:
            if attack1.A23layers >= 1:
                attack1.A23layers -= 1
        #司空震被动
        if attack1.Ahero == 22:
            if attack1.A22layers < 3:
                attack1.A22layers += 1
            if attack1.A22big > attack1.game_turn:
                attack1.A22layers = 3
        #镜被动
        if attack1.Ahero == 18:
            m = attack1.Amovement_speed
            attack1.Amovement_speed = attack1.AHP
            attack1.AHP = m
            attack1.Aissuper_armor = 1
            m = attack1.Amovement_speed * 0.05
            m = round(m)
            attack1.AHP += m
        #关羽被动
        if attack1.Ahero == 16:
            m = attack1.Amovement_speed * 0.22
            m = round(m)
            attack1.Amovement_speed -= m
        #蒙恬被动
        if attack1.Ahero == 14:
            m = (attack1.Amax_HP - attack1.AHP) * 0.07
            m = round(m)
            attack1.AHP += m
        #澜被动
        if attack1.Ahero == 12:
            attack1.AHP += 200
        #孙尚香被动
        if attack1.Ahero == 11:
            if attack1.Aherocooldown >= 1:
                attack1.Aherocooldown -= 1
        #花木兰被动
        if attack1.Ahero == 10:
            if attack1.A10form == 1:
                if attack1.A10heavy_layers != 0:
                    attack1.A10heavy_layers = 0
                    ahero10_passive1(attack1,attack1.A10heavy_layers,attack1.A10oldheavy_layers,attack1.A10form,attack1.A10old_form)
            if attack1.A10form == 0:
                if attack1.A10light_layers < 3:
                    attack1.A10light_layers += 1
                if attack1.A10light_layers == 3:
                    b_slice(attack1)
                    attack1.A10light_layers = 0
        # 吕布被动
        if attack1.Ahero == 9:
            attack1.Aistrue_damage = 1
            attack1.A9layers = 1
            ahero9_passive(attack1, attack1.A9layers, attack1.A9old_layers)
        # 孙策被动
        if attack1.Ahero == 7:
            attack1.AHP += 250
        if attack1.Bhero == 7:
            attack1.Bphysical_defense += 180
        # 貂蝉被动
        if attack1.Ahero == 4:
            attack1.Bphysical_defense = attack1.Bphysical_defense * (1 - 0.33)
            attack1.Bphysical_defense = round(attack1.Bphysical_defense)
            attack1.Bmovement_speed = attack1.Bmovement_speed * (1 - 0.16)
            attack1.Bmovement_speed = round(attack1.Bmovement_speed)
            attack1.Adamage_bonus += 8
        # 典韦被动
        if attack1.Ahero == 3:
                attack1.Aphysical_attack += 33
        # 狂铁被动
        if attack1.Ahero == 5:
            if attack1.A5layers == 3:
                attack1.Ashield += attack1.Adamage * 1.5
                attack1.Ashield = round(attack1.Ashield)
            if attack1.A5layers != 0:
                attack1.A5layers = 0
            elif attack1.A5layers == 0:
                attack1.A5layers += 1
            ahero5_passive(attack1, attack1.A5layers, attack1.A5old_layers)

        #孙悟空被动
        if attack1.Bhero == 1:
            m = random.randint(1, 100)
            if attack1.Bcritical_rate >= m:
                attack1.Bshield += attack1.Bphysical_attack
        attack1.game_turn += 1
        if attack1.A81 == 1:
            m = attack1.Amax_HP * 0.02
            m = round(m)
            attack1.Aall81damage += m
            attack1.AHP += m
        if attack1.B81 == 1:
            m = attack1.Bmax_HP * 0.02
            m = round(m)
            attack1.Ball81damage += m
            attack1.BHP += m
        if attack1.Aherocooldown >= 1:
            attack1.Aherocooldown -= 1
        if attack1.Bherocooldown >= 1:
            attack1.Bherocooldown -= 1
        skillcooldownturn(attack1)
        settle_yao_star(attack1)
        if attack1.Aslice > 0:
            attack1.Aslice -= 1
            if attack1.Aslice == 0:
                a_slice_restore(attack1)
        if attack1.Bslice > 0:
            attack1.Bslice -= 1
            if attack1.Bslice == 0:
                b_slice_restore(attack1)
        messagebox.showinfo("伤害结果",f"主伤害:{attack1.Adamage}吸血:{attack1.Alifesteal}烈火增伤:{attack1.A61damage}血手增伤:{attack1.A60damage}红莲增伤:{attack1.A59damage}宗师增伤:{attack1.A45damage}末世增伤:{attack1.A42damage}反甲反伤:{attack1.B35damage}伽罗增伤:{attack1.A29damage}橘子增伤:{attack1.A28damage}老虎增伤:{attack1.A27damage}达摩增伤:{attack1.A25damage}虞姬增伤:{attack1.A21damage}诸葛增伤:{attack1.A15damage}马可增伤:{attack1.A8damage}鲁班增伤:{attack1.A6damage}马超增伤:{attack1.A2damage}")
        attack1.Aalldamage += attack1.Adamage
        attack1.Aalllifesteal += attack1.Alifesteal
        attack1.Aall42damage += attack1.A42damage
        attack1.Aall45damage += attack1.A45damage
        attack1.Aall59damage += attack1.A59damage
        attack1.Aall60damage += attack1.A60damage
        attack1.Aall61damage += attack1.A61damage
        attack1.Aall2damage += attack1.A2damage
        attack1.Aall6damage += attack1.A6damage
        attack1.Aall8damage += attack1.A8damage
        attack1.Aall15damage += attack1.A15damage
        attack1.Aall21damage += attack1.A21damage
        attack1.Aall25damage += attack1.A25damage
        attack1.Aall27damage += attack1.A27damage
        attack1.Aall28damage += attack1.A28damage
        attack1.Ball35damage += attack1.B35damage
    else:
        messagebox.showinfo("信息","闪避成功")
        attack1.game_turn += 1
        if attack1.A81 == 1:
            m = attack1.Amax_HP * 0.02
            m = round(m)
            attack1.Aall81damage += m
            attack1.AHP += m
        if attack1.B81 == 1:
            m = attack1.Bmax_HP * 0.02
            m = round(m)
            attack1.Ball81damage += m
            attack1.BHP += m
        if attack1.Aherocooldown >= 1:
            attack1.Aherocooldown -= 1
        if attack1.Bherocooldown >= 1:
            attack1.Bherocooldown -= 1
        skillcooldownturn(attack1)
        settle_yao_star(attack1)
        if attack1.Aslice > 0:
            attack1.Aslice -= 1
            if attack1.Aslice == 0:
                a_slice_restore(attack1)
        if attack1.Bslice > 0:
            attack1.Bslice -= 1
            if attack1.Bslice == 0:
                b_slice_restore(attack1)
        #吕布被动
        if attack1.Ahero == 9:
            attack1.Aistrue_damage = 0
            attack1.A9layers = 0
            ahero9_passive(attack1,attack1.A9layers,attack1.A9old_layers)
        #马可被动
        if attack1.Ahero == 8:
            attack1.A8layers = 0
        #马超被动
        if attack1.Bhero == 2:
            attack1.Bmovement_speed += 350
"""B攻击"""
def amonsters(attack2:game_main):
    if not attack2.battle_started or attack2.Amax_HP <= 0 or attack2.Bmax_HP <= 0:
        messagebox.showwarning("提示", "请先选择英雄并点击“开始战斗”")
        return
    attack2.Bdamage = 0
    attack2.Blifesteal = 0
    attack2.B61damage = 0
    attack2.B60damage = 0
    attack2.B59damage = 0
    attack2.B45damage = 0
    attack2.B42damage = 0
    attack2.A35damage = 0
    attack2.B29damage = 0
    attack2.B28damage = 0
    attack2.B27damage = 0
    attack2.B25damage = 0
    attack2.B21damage = 0
    attack2.B15damage = 0
    attack2.B8damage = 0
    attack2.B6damage = 0
    attack2.B2damage = 0
    m = random.randint(1, 10000)
    enemy = (attack2.Amovement_speed * (1 + attack2.Amovement_speed_bonus * 0.01) - (attack2.Bmovement_speed * (1 + attack2.Bmovement_speed_bonus * 0.01) + attack2.Bmovement_speed_value)) * (1 - (attack2.Bmovement_speed_reduction * 0.01))
    enemy = round(enemy, 0)
    # 计算随机穿透值
    random_penetrate = random.randint(attack2.Bphysical_penetration_random_min,attack2.Bphysical_penetration_random_max)
    if m >= enemy:
        # 主伤害
        # 计算暴击随机值
        m = random.randint(1, 100)
        eff_def = max(0, attack2.Aphysical_defense - random_penetrate)
        eff_dr = effective_dr(attack2.Adamage_reduction)
        eff_crit_red = max(0, 1 - attack2.Acritical_reduction * 0.01)
        if attack2.Bcritical_rate >= m:
            winsound.PlaySound(attack2.sound_path2, winsound.SND_FILENAME | winsound.SND_ASYNC)
            if attack2.Bistrue_damage != 1:
                attack2.Bdamage = (attack2.Bphysical_attack * (1 + (1 + attack2.Bcritical_damage * 0.01)) * (1 + attack2.Bdamage_bonus * 0.01)) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) * eff_crit_red - attack2.Adamage_block
            else:
                attack2.Bdamage = (attack2.Bphysical_attack * (1 + (1 + attack2.Bcritical_damage * 0.01)) * (1 + attack2.Bdamage_bonus * 0.01)) * (1 - eff_dr * 0.01) * eff_crit_red - attack2.Adamage_block
            if attack2.Bhero == 29:
                attack2.BHP += 300
                m = attack2.Amovement_speed * 0.35
                m = round(m)
                attack2.Amovement_speed -= m
        else:
            winsound.PlaySound(attack2.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
            if attack2.Bistrue_damage != 1:
                attack2.Bdamage = (attack2.Bphysical_attack * (1 + attack2.Bdamage_bonus * 0.01)) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            else:
                attack2.Bdamage = (attack2.Bphysical_attack * (1 + attack2.Bdamage_bonus * 0.01)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
        attack2.Bdamage = max(0, round(attack2.Bdamage))

        if attack2.Ahero == 33:
            attack2.A33layers += attack2.Bdamage
        elif attack2.Bistrue_damage != 1:
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.Bdamage
            elif attack2.Bdamage >= attack2.Ashield:
                attack2.AHP -= attack2.Bdamage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.Bdamage <= attack2.Ashield:
                attack2.Ashield -= attack2.Bdamage
        elif attack2.Bistrue_damage == 1:
            attack2.AHP -= attack2.Bdamage
        #计算吸血
        m = attack2.Bdamage * attack2.Bphysical_lifesteal * 0.01 * (1 + attack2.Blifesteal_bonus * 0.01) * (1 - attack2.Aheal_suppression * 0.01)
        m = round(m)
        attack2.Blifesteal = m
        attack2.BHP += attack2.Blifesteal
        #烈火增伤
        if attack2.B61 == 1:
            enemy = (attack2.Amovement_speed * (1 + attack2.Amovement_speed_bonus * 0.01) - (attack2.Bmovement_speed * (1 + attack2.Bmovement_speed_bonus * 0.01) + attack2.Bmovement_speed_value)) * (1 - (attack2.Bmovement_speed_reduction * 0.01))
            enemy = round(enemy, 0)
            attack2.B61hit = 0
            for i in range(3):
                m = random.randint(1, 10000)
                if m >= enemy:
                    attack2.B61hit += 1
            attack2.B61damage = (attack2.Amax_HP - attack2.AHP) * 0.08 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            attack2.B61damage = max(0, round(attack2.B61damage)) * attack2.B61hit
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B61damage
            elif attack2.B61damage >= attack2.Ashield:
                attack2.AHP -= attack2.B61damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B61damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B61damage
        #血手增伤
        if attack2.B60 == 1:
            m = attack2.Bmax_HP * 0.06 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            m = max(0, round(m))
            attack2.B60damage = m
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B60damage
            elif attack2.B60damage >= attack2.Ashield:
                attack2.AHP -= attack2.B60damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B60damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B60damage
        #宗师增伤
        if attack2.B45 == 1:
            if attack2.B45layers == 1:
                m = attack2.Bphysical_attack * 0.8 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                m = max(0, round(m))
                attack2.B45damage = m
                if attack2.Ashield == 0:
                    attack2.AHP -= attack2.B45damage
                elif attack2.B45damage >= attack2.Ashield:
                    attack2.AHP -= attack2.B45damage - attack2.Ashield
                    attack2.Ashield = 0
                elif attack2.B45damage <= attack2.Ashield:
                    attack2.Ashield -= attack2.B45damage
        #红莲增伤
        if attack2.B59 == 1:
            m = (175 + attack2.BHP * 0.08) * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            m = max(0, round(m))
            attack2.B59damage = m
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B59damage
            elif attack2.B59damage >= attack2.Ashield:
                attack2.AHP -= attack2.B59damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B59damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B59damage

        #末世增伤
        if attack2.B42 == 1:
            m = attack2.AHP * 0.15 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            m = max(0, round(m))
            attack2.B42damage = m
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B42damage
            elif attack2.B42damage >= attack2.Ashield:
                attack2.AHP -= attack2.B42damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B42damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B42damage
        #反甲反伤
        m = 0
        for i in attack2.Aequipment_list:
            if i == 35:
                m = attack2.Bdamage * 0.35 * (1 - effective_dr(attack2.Bdamage_reduction) * 0.01) - attack2.Bdamage_block
                m = max(0, round(m))
                attack2.A35damage = m
                attack2.BHP -= attack2.A35damage
            m += 1
        #杨戬增伤
        if attack2.Bhero == 32:
            if attack2.B32layers2 == 1:
                attack2.AHP -= 100
                attack2.BHP += 200
        #伽罗增伤
        if attack2.Bhero == 29:
            attack2.B29damage = attack2.Ashield * 0.4 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            attack2.B29damage = max(0, round(attack2.B29damage))
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B29damage
            elif attack2.B29damage >= attack2.Ashield:
                attack2.AHP -= attack2.B29damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B29damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B29damage
        #橘子增伤
        if attack2.Bhero == 28:
            if attack2.B28layers == 1:
                m = attack2.Bphysical_defense * 0.7
                m = round(m)
                attack2.Bshield += m
            if attack2.B28layers == 2:
                attack2.B28damage = attack2.Bphysical_attack * (1 + (attack2.Bmax_HP - attack2.BHP) / attack2.Bmax_HP) * (1 + (attack2.Amax_HP - attack2.AHP) / attack2.Amax_HP) * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B28damage = max(0, round(attack2.B28damage))
                if attack2.Ashield == 0:
                    attack2.AHP -= attack2.B28damage
                elif attack2.B28damage >= attack2.Ashield:
                    attack2.AHP -= attack2.B28damage - attack2.Ashield
                    attack2.Ashield = 0
                elif attack2.B28damage <= attack2.Ashield:
                    attack2.Ashield -= attack2.B28damage
                attack2.B28layers = 0
            if attack2.B28layers == 3:
                attack2.Bdamage_bonus += 5
                attack2.Bphysical_penetration_percentage += 4
        #老虎增伤
        if attack2.Bhero == 27:
            if attack2.B27layers3 == 1:
                attack2.B27layers3 = 0
                attack2.B27damage = attack2.Bphysical_attack * 1.5 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B27damage = max(0, round(attack2.B27damage))
                if attack2.Ashield == 0:
                    attack2.AHP -= attack2.B27damage
                elif attack2.B27damage >= attack2.Ashield:
                    attack2.AHP -= attack2.B27damage - attack2.Ashield
                    attack2.Ashield = 0
                elif attack2.B27damage <= attack2.Ashield:
                    attack2.Ashield -= attack2.B27damage
        #达摩增伤
        if attack2.Bhero == 25:
            if attack2.B25layers == 1:
                attack2.B25damage = attack2.Bphysical_attack * 1.2 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B25damage = max(0, round(attack2.B25damage))
                attack2.AHP -= attack2.B25damage
                attack2.B25layers = 0
                attack2.Bphysical_defense -= 450
                attack2.Bphysical_penetration_percentage -= 25
                attack2.BHP += 300
        #虞姬增伤
        if attack2.Bhero == 21:
            if attack2.B21layers == 1:
                attack2.B21layers = 0
                attack2.B21damage = (attack2.Bphysical_attack + (attack2.Amax_HP - attack2.AHP) * 0.87) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B21damage = max(0, round(attack2.B21damage))
                if attack2.Ashield == 0:
                    attack2.AHP -= attack2.B21damage
                elif attack2.B21damage >= attack2.Ashield:
                    attack2.AHP -= attack2.B21damage - attack2.Ashield
                    attack2.Ashield = 0
                elif attack2.B21damage <= attack2.Ashield:
                    attack2.Ashield -= attack2.B21damage
                attack2.Bdamage_bonus += 30
                attack2.Bdamage_reduction -= 70
        #诸葛增伤
        if attack2.Bhero == 15:
            if attack2.B15layers >= 4:
                attack2.B15layers -= 4
                attack2.B15damage = attack2.Bphysical_attack * (1 + ((attack2.Amax_HP - attack2.AHP) / attack2.Amax_HP) * 5) * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B15damage = max(0, round(attack2.B15damage))
                if attack2.Ashield == 0:
                    attack2.AHP -= attack2.B15damage
                elif attack2.B15damage >= attack2.Ashield:
                    attack2.AHP -= attack2.B15damage - attack2.Ashield
                    attack2.Ashield = 0
                elif attack2.B15damage <= attack2.Ashield:
                    attack2.Ashield -= attack2.B15damage
        # 马可增伤
        if attack2.Bhero == 8:
            if attack2.B8layers == 3:
                attack2.B8damage = attack2.Bphysical_attack * 0.8 * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_dr * 0.01) - attack2.Adamage_block
                attack2.B8damage = max(0, round(attack2.B8damage))
            else:
                attack2.B8layers += 1
            attack2.AHP -= attack2.B8damage

        # 鲁班增伤
        if attack2.Bhero == 6:
            enemy = (attack2.Amovement_speed * (1 + attack2.Amovement_speed_bonus * 0.01) - (attack2.Bmovement_speed * (1 + attack2.Bmovement_speed_bonus * 0.01) + attack2.Bmovement_speed_value)) * (1 - (attack2.Bmovement_speed_reduction * 0.01))
            enemy = round(enemy, 0)
            attack2.B6hit = 0
            for i in range(3):
                m = random.randint(1, 10000)
                if m >= enemy:
                    attack2.B6hit += 1
            attack2.B6damage = attack2.Amax_HP * (0.06 + (attack2.Bphysical_attack / 100) * 0.01) * (1 + attack2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            attack2.B6damage = max(0, round(attack2.B6damage)) * attack2.B6hit
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B6damage
            elif attack2.B6damage >= attack2.Ashield:
                attack2.AHP -= attack2.B6damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B6damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B6damage
        # 马超增伤
        if attack2.B2gun >= 1:
            attack2.B2damage = ((attack2.Bmovement_speed * (1 + attack2.Bmovement_speed_bonus * 0.01) - attack2.Amovement_speed_value) * 0.15 * (1 + attack2.Bdamage_bonus * 0.01)) * (1 - eff_def * (1 - attack2.Bphysical_penetration_percentage * 0.01) / (attack2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - attack2.Adamage_block
            attack2.B2damage = max(0, round(attack2.B2damage,0))
            attack2.B2heal = 200 + attack2.Bphysical_attack * 0.1
            attack2.B2heal = round(attack2.B2heal,0)
            if attack2.Ashield == 0:
                attack2.AHP -= attack2.B2damage
            elif attack2.B2damage >= attack2.Ashield:
                attack2.AHP -= attack2.B2damage - attack2.Ashield
                attack2.Ashield = 0
            elif attack2.B2damage <= attack2.Ashield:
                attack2.Ashield -= attack2.B2damage
            attack2.BHP += attack2.B2heal
            attack2.B2gun -= 1
        #碎盾皿
        if attack2.A84 == 1:
            if attack2.Ashield == 0 and attack2.A84oldshield == 1:
                attack2.AHP += 300
                attack2.Amovement_speed += 150
                attack2.Adamage_bonus += 5
                attack2.A84oldshield = 0
            elif attack2.Ashield > 0:
                attack2.A84oldshield = 1
        #回响之杖被动
        if attack2.B79 == 1:
            if attack2.B79layers == -1:
                attack2.B79layers = attack2.game_turn + 3
        #肉野刀被动
        if attack2.B78 == 1:
            attack2.BHP += 200
        #反噬被动
        if attack2.A73layers == 1:
            attack2.A73layers = 0
            m = attack2.Bmovement_speed * 0.15
            m = round(m)
            attack2.Bmovement_speed -= m
        #因果报应被动
        if attack2.A71 == 1:
            m = attack2.Bdamage * 0.07
            m = round(m)
            attack2.Aphysical_attack += m
            attack2.Ashield += m
        #龙鳞甲被动
        if attack2.A67 == 1:
            if attack2.Aphysical_defense >= 1:
                attack2.Aphysical_defense -= 80
                if attack2.Aphysical_defense < 0:
                    attack2.Aphysical_defense = 0
            attack2.Amovement_speed += 250
        #护手被动
        if attack2.A66 == 1:
            if attack2.A66oldHP > attack2.AHP:
                m = (attack2.A66oldHP - attack2.AHP) * 0.8
                m = round(m)
                attack2.Ashield += m
                attack2.Aall66damage += m
                attack2.A66oldHP = attack2.AHP
            else:
                attack2.A66oldHP = attack2.AHP
        #疾跑被动
        if attack2.A65 == 1:
            attack2.Amovement_speed += 120
        #破盾晶石
        if attack2.B63 == 1:
            m = attack2.Ashield * 0.3
            m = round(m)
            attack2.Ball63damage += m
            attack2.Ashield -= m
            attack2.Bmax_HP += 150
            attack2.BHP += 150
        #凝冰之息被动
        if attack2.B62 == 1:
            m = attack2.Amovement_speed * 0.12
            m = round(m)
            attack2.Amovement_speed -= m
            attack2.Bmovement_speed_value += 40
        #红莲斗篷被动
        if attack2.B59 == 1:
            attack2.Bheal_suppression += 1
        #制裁之刃被动
        if attack2.B58 == 1:
            attack2.Bheal_suppression += 2
        #守卫之灵被动
        if attack2.A57 == 1:
            m = attack2.Aphysical_defense * 0.2
            m = round(m)
            attack2.Aall57damage += m
            attack2.Ashield += m
        #绝望护盾被动
        if attack2.B55 == 1:
            m = attack2.Bdamage * 0.3
            m = round(m)
            attack2.Ball55damage += m
            attack2.Bshield += m
        #极寒被动
        if attack2.A53 == 1:
            if attack2.A53layers < 3:
                attack2.A53layers += 1
        #苍穹被动
        if attack2.B50 == 1:
            attack2.Amovement_speed -= 250
        #宗师之力被动
        if attack2.B45layers == 1:
            if attack2.B45layers == 1:
                attack2.B45layers = 0
                attack2.Bmovement_speed_bonus -= 12
        # 不祥征兆被动
        if attack2.A44layers == 1:
            if attack2.A44layers == 1:
                attack2.A44layers = 0
                attack2.Bmovement_speed -= 600
                attack2.Adamage_reduction -= 15
        #暴烈被动
        if attack2.A40 == 1:
            if attack2.A40layers < 5:
                attack2.A40layers += 2
                if attack2.A40layers > 5:
                    attack2.A40layers = 5
        if attack2.B40 == 1:
            if attack2.B40layers >= 1:
                attack2.B40layers -= 1

        #老虎被动
        if attack2.Bhero == 27:
            if attack2.B27layers == 0:
                if attack2.B27layers2 == 1:
                    attack2.BHP += 500
                    attack2.Bdamage_bonus += 10
                    attack2.B27layers2 = 0
                if attack2.B27layers2 == 2:
                    attack2.BHP += 200
                    attack2.Bdamage_bonus += 20
                    attack2.B27layers2 = 0
            if attack2.B27layers == 1:
                if attack2.B27layers2 == 1:
                    attack2.Bshield += attack2.Bphysical_defense
                    attack2.B27layers2 = 0
                if attack2.B27layers2 == 2:
                    attack2.Bphysical_defense += 400
                    attack2.Bmovement_speed_reduction += 5
                    attack2.B27layers2 = 0
        if attack2.Ahero == 32:
            if attack2.A32layers < 10:
                attack2.A32layers += 1
        #百里玄策被动
        if attack2.Bhero == 31:
            if attack2.B31layers == 0:
                m = random.randint(1,100)
                if attack2.B31layers2 >= m:
                    attack2.B31layers = 1
                    attack2.B31layers2 = 50
                    apply_speed_cc(attack2, "A")
                else:
                    attack2.Bshield += attack2.Bphysical_attack
                    attack2.B31layers2 += 10
        #白起被动
        if attack2.Ahero == 26:
            if attack2.A26layers < 10:
                attack2.A26layers += 2
                if attack2.A26layers > 10:
                    attack2.A26layers = 10
        if attack2.Bhero == 26:
            if attack2.B26layers < 10:
                attack2.B26layers += 2
                if attack2.B26layers > 10:
                    attack2.B26layers = 10
        #公孙离被动
        if attack2.Bhero == 24:
            attack2.B24layers2 += 1
            attack2.Bmovement_speed_value += 300
        #百里守约被动
        if attack2.Bhero == 23:
            if attack2.B23layers >= 1:
                attack2.B23layers -= 1
        #司空震被动
        if attack2.Bhero == 22:
            if attack2.B22layers < 3:
                attack2.B22layers += 1
            if attack2.B22big > attack2.game_turn:
                attack2.B22layers = 3
        #镜被动
        if attack2.Bhero == 18:
            m = attack2.Bmovement_speed
            attack2.Bmovement_speed = attack2.BHP
            attack2.BHP = m
            attack2.Bissuper_armor = 1
            m = attack2.Bmovement_speed * 0.05
            m = round(m)
            attack2.BHP += m
        #关羽被动
        if attack2.Bhero == 16:
            m = attack2.Bmovement_speed * 0.22
            m = round(m)
            attack2.Bmovement_speed -= m
        #蒙恬被动
        if attack2.Bhero == 14:
            m = (attack2.Bmax_HP - attack2.BHP) * 0.07
            m = round(m)
            attack2.BHP += m
        #澜被动
        if attack2.Bhero == 12:
            attack2.BHP += 200
        #孙尚香被动
        if attack2.Bhero == 11:
            if attack2.Bherocooldown >= 1:
                attack2.Bherocooldown -= 1
        #花木兰被动
        if attack2.Bhero == 10:
            if attack2.B10form == 1:
                if attack2.B10heavy_layers != 0:
                    attack2.B10heavy_layers = 0
                    bhero10_passive1(attack2,attack2.B10heavy_layers,attack2.B10oldheavy_layers,attack2.B10form,attack2.B10old_form)
            if attack2.B10form == 0:
                if attack2.B10light_layers < 3:
                    attack2.B10light_layers += 1
                if attack2.B10light_layers == 3:
                    a_slice(attack2)
                    attack2.B10light_layers = 0
        #吕布被动
        if attack2.Bhero == 9:
            attack2.Bistrue_damage = 1
            attack2.B9layers = 1
            bhero9_passive(attack2, attack2.B9layers, attack2.B9old_layers)
        # 孙策被动
        if attack2.Bhero == 7:
            attack2.BHP += 250
        if attack2.Ahero == 7:
            attack2.Aphysical_defense += 180
        # 貂蝉被动
        if attack2.Bhero == 4:
            attack2.Aphysical_defense = attack2.Aphysical_defense * (1 - 0.33)
            attack2.Aphysical_defense = round(attack2.Aphysical_defense)
            attack2.Amovement_speed = attack2.Amovement_speed * (1 - 0.16)
            attack2.Amovement_speed = round(attack2.Amovement_speed)
            attack2.Bdamage_bonus += 8
        # 典韦被动
        if attack2.Bhero == 3:
            attack2.Bphysical_attack += 33
        # 狂铁被动
        if attack2.Bhero == 5:
            if attack2.B5layers == 3:
                attack2.Bshield += attack2.Bdamage * 1.5
                attack2.Bshield = round(attack2.Bshield)
            if attack2.B5layers != 0:
                attack2.B5layers = 0
            elif attack2.B5layers == 0:
                attack2.B5layers += 1
            bhero5_passive(attack2, attack2.B5layers, attack2.B5old_layers)
        #孙悟空被动
        if attack2.Ahero == 1:
            m = random.randint(1, 100)
            if attack2.Acritical_rate >= m:
                attack2.Ashield += attack2.Aphysical_attack
        attack2.game_turn += 1
        if attack2.A81 == 1:
            m = attack2.Amax_HP * 0.02
            m = round(m)
            attack2.Aall81damage += m
            attack2.AHP += m
        if attack2.B81 == 1:
            m = attack2.Bmax_HP * 0.02
            m = round(m)
            attack2.Ball81damage += m
            attack2.BHP += m
        if attack2.Bherocooldown >= 1:
            attack2.Bherocooldown -= 1
        if attack2.Aherocooldown >= 1:
            attack2.Aherocooldown -= 1
        skillcooldownturn(attack2)
        settle_yao_star(attack2)
        if attack2.Aslice > 0:
            attack2.Aslice -= 1
            if attack2.Aslice == 0:
                a_slice_restore(attack2)
        if attack2.Bslice > 0:
            attack2.Bslice -= 1
            if attack2.Bslice == 0:
                b_slice_restore(attack2)
        messagebox.showinfo("伤害结果", f"主伤害:{attack2.Bdamage}吸血:{attack2.Blifesteal}烈火增伤:{attack2.B61damage}血手增伤:{attack2.B60damage}红莲增伤:{attack2.B59damage}宗师增伤:{attack2.B45damage}末世增伤:{attack2.B42damage}反甲反伤:{attack2.A35damage}伽罗增伤:{attack2.B29damage}橘子增伤:{attack2.B28damage}老虎增伤:{attack2.B27damage}达摩增伤:{attack2.B25damage}虞姬增伤:{attack2.B21damage}诸葛增伤:{attack2.B15damage}马可增伤:{attack2.B8damage}鲁班增伤:{attack2.B6damage}马超增伤:{attack2.B2damage}")
        attack2.Balldamage += attack2.Bdamage
        attack2.Balllifesteal += attack2.Blifesteal
        attack2.Ball42damage += attack2.B42damage
        attack2.Ball45damage += attack2.B45damage
        attack2.Ball59damage += attack2.B59damage
        attack2.Ball60damage += attack2.B60damage
        attack2.Ball61damage += attack2.B61damage
        attack2.Ball2damage += attack2.B2damage
        attack2.Ball6damage += attack2.B6damage
        attack2.Ball8damage += attack2.B8damage
        attack2.Ball15damage += attack2.B15damage
        attack2.Ball21damage += attack2.B21damage
        attack2.Ball25damage += attack2.B25damage
        attack2.Ball27damage += attack2.B27damage
        attack2.Ball28damage += attack2.B28damage
        attack2.Aall35damage += attack2.A35damage
    else:
        messagebox.showinfo("信息","闪避成功")
        attack2.game_turn += 1
        if attack2.A81 == 1:
            m = attack2.Amax_HP * 0.02
            m = round(m)
            attack2.Aall81damage += m
            attack2.AHP += m
        if attack2.B81 == 1:
            m = attack2.Bmax_HP * 0.02
            m = round(m)
            attack2.Ball81damage += m
            attack2.BHP += m
        if attack2.Bherocooldown >= 1:
            attack2.Bherocooldown -= 1
        if attack2.Aherocooldown >= 1:
            attack2.Aherocooldown -= 1
        skillcooldownturn(attack2)
        settle_yao_star(attack2)
        if attack2.Aslice > 0:
            attack2.Aslice -= 1
            if attack2.Aslice == 0:
                a_slice_restore(attack2)
        if attack2.Bslice > 0:
            attack2.Bslice -= 1
            if attack2.Bslice == 0:
                b_slice_restore(attack2)
        #吕布被动
        if attack2.Bhero == 9:
            attack2.Bistrue_damage = 0
            attack2.B9layers = 0
            bhero9_passive(attack2, attack2.B9layers, attack2.B9old_layers)
        # 马可被动
        if attack2.Bhero == 8:
            attack2.B8layers = 0
        #马超被动
        if attack2.Ahero == 2:
            attack2.Amovement_speed += 350
#A野怪
def battack(monsters1:game_main):
    if not monsters1.battle_started or monsters1.Amax_HP <= 0 or monsters1.Bmax_HP <= 0:
        messagebox.showwarning("提示", "请先选择英雄并点击“开始战斗”")
        return
    winsound.PlaySound(monsters1.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    monsters1.AHP += 50
    monsters1.Aphysical_attack += 10
    monsters1.Aphysical_defense += 8
    # 肉野刀被动
    if monsters1.A78 == 1:
        monsters1.AHP += 100
        monsters1.Aphysical_attack += 10
        monsters1.Aphysical_defense += 4
        monsters1.Amax_HP += 250
    #反噬被动
    if monsters1.A73 == 1:
        if monsters1.A73layers == 0:
            monsters1.A73layers = 1
    #野刀被动
    if monsters1.A70 == 1:
        monsters1.AHP += 100
        monsters1.Aphysical_attack += 10
        monsters1.Aphysical_defense += 4
        monsters1.Aphysical_penetration_percentage += 2
    #野区精灵被动
    if monsters1.A64 == 1:
        random_penetrate = random.randint(monsters1.Aphysical_penetration_random_min,monsters1.Aphysical_penetration_random_max)
        eff_def = max(0, monsters1.Bphysical_defense - random_penetrate)
        eff_dr = effective_dr(monsters1.Bdamage_reduction)
        m = monsters1.BHP * 0.12 * (1 + monsters1.Adamage_bonus * 0.01) * (1 - eff_def * (1 - monsters1.Aphysical_penetration_percentage * 0.01) / (monsters1.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - monsters1.Bdamage_block
        m = max(0, round(m))
        monsters1.A64damage = m
        monsters1.Aall64damage += m
        if monsters1.Bshield == 0:
            monsters1.BHP -= monsters1.A64damage
        elif monsters1.A64damage >= monsters1.Bshield:
            monsters1.BHP -= monsters1.A64damage - monsters1.Bshield
            monsters1.Bshield = 0
        elif monsters1.A64damage <= monsters1.Bshield:
            monsters1.Bshield -= monsters1.A64damage
    #极寒被动
    if monsters1.B53 == 1:
        if monsters1.B53layers != 0:
            monsters1.B53layers = 0
    #宗师之力被动
    if monsters1.A45 == 1:
        if monsters1.A45layers == 0:
            monsters1.A45layers = 1
            monsters1.Amovement_speed_bonus += 12
    # 不祥征兆被动
    if monsters1.A44 == 1:
        if monsters1.A44layers == 0:
            monsters1.A44layers = 1
            monsters1.Adamage_reduction += 15
    #霸者重装被动
    if monsters1.A43 == 1:
        m = monsters1.Amax_HP * 0.03
        m = round(m)
        monsters1.Aall43damage += m
        monsters1.AHP += m
    if monsters1.B43 == 1:
        m = monsters1.Bmax_HP * 0.03
        m = round(m)
        monsters1.Ball43damage += m
        monsters1.BHP += m
    # 暴烈被动
    if monsters1.A40 == 1:
        if monsters1.A40layers < 5:
            monsters1.A40layers += 1
    #杨戬被动
    if monsters1.Ahero == 32:
        if monsters1.A32layers < 10:
            monsters1.A32layers += 1
    #橘子被动
    if monsters1.Ahero == 28:
        if monsters1.A28layers < 3:
            monsters1.A28layers += 1
        elif monsters1.A28layers == 3:
            monsters1.A28layers = 1
    #老虎被动
    if monsters1.Ahero == 27:
        if monsters1.A27layers2 < 2:
            monsters1.A27layers2 += 1
    #白起被动
    if monsters1.Bhero == 26:
        if monsters1.B26layers >= 1:
            monsters1.B26layers -= 3
            if monsters1.B26layers < 0:
                monsters1.B26layers = 0
    #达摩被动
    if monsters1.Ahero == 25:
        monsters1.Ashield += 50
        if monsters1.A25layers == 0:
            monsters1.A25layers = 1
            monsters1.Aphysical_defense += 450
            monsters1.Aphysical_penetration_percentage += 25
    #公孙离被动
    if monsters1.Ahero == 24:
        if monsters1.A24layers == 0:
            monsters1.A24layers = 1
            monsters1.Adamage_bonus += 50
        elif monsters1.A24layers == 1:
            monsters1.A24layers = 0
            monsters1.Adamage_bonus -= 50
            monsters1.Amovement_speed += 100000
            monsters1.Aherocooldown += 2
            monsters1.A24layers2 += 1
    #百里守约被动
    if monsters1.Ahero == 23:
        if monsters1.A23layers < 5:
            monsters1.A23layers += 2
            if monsters1.A23layers > 5:
                monsters1.A23layers = 5
    #司空震被动
    if monsters1.Ahero == 22:
        if monsters1.A22layers == 3:
            monsters1.A22layers = 0
            if monsters1.A22buff_end <= 0:
                monsters1.Adamage_bonus += 105
            monsters1.A22buff_end = monsters1.game_turn + 4
            m = monsters1.Amax_HP * 0.15
            m = round(m)
            monsters1.Ashield += m
            monsters1.Amovement_speed += m
    #虞姬被动
    if monsters1.Ahero == 21:
        if monsters1.A21layers == 0:
            monsters1.A21layers = 1
            monsters1.Adamage_bonus -= 30
            monsters1.Adamage_reduction += 70
    #镜被动
    if monsters1.Ahero == 18:
        monsters1.Aissuper_armor = 0
        monsters1.Amovement_speed += 1000
    #元歌被动
    if monsters1.Ahero == 17:
        if monsters1.Ashield < 2000:
            monsters1.Ashield += 2000
    #关羽被动
    if monsters1.Ahero == 16:
        if monsters1.Amovement_speed < 4000:
            monsters1.Amovement_speed += 1600
    #诸葛被动
    if monsters1.Ahero == 15:
        monsters1.A15layers += 1
    #蒙恬被动
    if monsters1.Ahero == 14:
        if monsters1.A14layers < 4:
            monsters1.A14layers += 1
            monsters1.Aphysical_lifesteal += 5
            monsters1.Adamage_bonus += 15
            monsters1.Adamage_reduction += 13
    #澜被动
    if monsters1.Ahero == 12:
        m = monsters1.Amovement_speed * 0.08
        m = round(m)
        monsters1.Amovement_speed += m
    #木兰被动
    if monsters1.Ahero == 10:
        if monsters1.A10form == 1:
            if monsters1.A10heavy_layers < 2:
                monsters1.A10heavy_layers += 1
                ahero10_passive1(monsters1,monsters1.A10heavy_layers,monsters1.A10oldheavy_layers,monsters1.A10form,monsters1.A10old_form)
    #马可被动
    if monsters1.Ahero == 8:
        monsters1.A8layers = 0
    #狂铁被动
    if monsters1.Ahero == 5:
        if monsters1.A5layers < 3:
            monsters1.A5layers += 1
        ahero5_passive(monsters1, monsters1.A5layers, monsters1.A5old_layers)
    # 典韦被动
    if monsters1.Ahero == 3:
        monsters1.Aphysical_attack += 55
    #马超被动
    if monsters1.Ahero == 2:
        if monsters1.A2gun < 4:
            monsters1.A2gun += 1
            monsters1.BHP -= 50
    monsters1.game_turn += 1
    if monsters1.A81 == 1:
        m = monsters1.Amax_HP * 0.02
        m = round(m)
        monsters1.Aall81damage += m
        monsters1.AHP += m
    if monsters1.B81 == 1:
        m = monsters1.Bmax_HP * 0.02
        m = round(m)
        monsters1.Ball81damage += m
        monsters1.BHP += m
    if monsters1.Aherocooldown >= 1:
        monsters1.Aherocooldown -= 1
    if monsters1.Bherocooldown >= 1:
        monsters1.Bherocooldown -= 1
    skillcooldownturn(monsters1)
    settle_yao_star(monsters1)
    if monsters1.Aslice > 0:
        monsters1.Aslice -= 1
        if monsters1.Aslice == 0:
            a_slice_restore(monsters1)
    if monsters1.Bslice > 0:
        monsters1.Bslice -= 1
        if monsters1.Bslice == 0:
            b_slice_restore(monsters1)

#B野怪
def bmonsters(monsters2:game_main):
    if not monsters2.battle_started or monsters2.Amax_HP <= 0 or monsters2.Bmax_HP <= 0:
        messagebox.showwarning("提示", "请先选择英雄并点击“开始战斗”")
        return
    winsound.PlaySound(monsters2.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    monsters2.BHP += 50
    monsters2.Bphysical_attack += 10
    monsters2.Bphysical_defense += 8
    # 肉野刀被动
    if monsters2.B78 == 1:
        monsters2.BHP += 100
        monsters2.Bphysical_attack += 10
        monsters2.Bphysical_defense += 4
        monsters2.Bmax_HP += 250
    # 反噬被动
    if monsters2.B73 == 1:
        if monsters2.B73layers == 0:
            monsters2.B73layers = 1
    # 野刀被动
    if monsters2.B70 == 1:
        monsters2.BHP += 100
        monsters2.Bphysical_attack += 10
        monsters2.Bphysical_defense += 4
        monsters2.Bphysical_penetration_percentage += 2
    # 野区精灵被动
    if monsters2.B64 == 1:
        random_penetrate = random.randint(monsters2.Bphysical_penetration_random_min,monsters2.Bphysical_penetration_random_max)
        eff_def = max(0, monsters2.Aphysical_defense - random_penetrate)
        eff_dr = effective_dr(monsters2.Adamage_reduction)
        m = monsters2.AHP * 0.12 * (1 + monsters2.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - monsters2.Bphysical_penetration_percentage * 0.01) / (monsters2.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - monsters2.Adamage_block
        m = max(0, round(m))
        monsters2.B64damage = m
        monsters2.Ball64damage += m
        if monsters2.Ashield == 0:
            monsters2.AHP -= monsters2.B64damage
        elif monsters2.B64damage >= monsters2.Ashield:
            monsters2.AHP -= monsters2.B64damage - monsters2.Ashield
            monsters2.Ashield = 0
        elif monsters2.B64damage <= monsters2.Ashield:
            monsters2.Ashield -= monsters2.B64damage
    # 极寒被动
    if monsters2.A53 == 1:
        if monsters2.A53layers != 0:
            monsters2.A53layers = 0
    # 宗师之力被动
    if monsters2.B45 == 1:
        if monsters2.B45layers == 0:
            monsters2.B45layers = 1
            monsters2.Bmovement_speed_bonus += 12
    # 不祥征兆被动
    if monsters2.B44 == 1:
        if monsters2.B44layers == 0:
            monsters2.B44layers = 1
            monsters2.Bdamage_reduction += 15
    # 霸者重装被动
    if monsters2.A43 == 1:
        m = monsters2.Amax_HP * 0.03
        m = round(m)
        monsters2.Aall43damage += m
        monsters2.AHP += m
    if monsters2.B43 == 1:
        m = monsters2.Bmax_HP * 0.03
        m = round(m)
        monsters2.Ball43damage += m
        monsters2.BHP += m
    # 暴烈被动
    if monsters2.B40 == 1:
        if monsters2.B40layers < 5:
            monsters2.B40layers += 1
    # 杨戬被动
    if monsters2.Bhero == 32:
        if monsters2.B32layers < 10:
            monsters2.B32layers += 1
    # 橘子被动
    if monsters2.Bhero == 28:
        if monsters2.B28layers < 3:
            monsters2.B28layers += 1
        elif monsters2.B28layers == 3:
            monsters2.B28layers = 1
    # 老虎被动
    if monsters2.Bhero == 27:
        if monsters2.B27layers2 < 2:
            monsters2.B27layers2 += 1
    # 白起被动
    if monsters2.Ahero == 26:
        if monsters2.A26layers >= 1:
            monsters2.A26layers -= 3
            if monsters2.A26layers < 0:
                monsters2.A26layers = 0
    # 达摩被动
    if monsters2.Bhero == 25:
        monsters2.Bshield += 50
        if monsters2.B25layers == 0:
            monsters2.B25layers = 1
            monsters2.Bphysical_defense += 450
            monsters2.Bphysical_penetration_percentage += 25
    #公孙离被动
    if monsters2.Bhero == 24:
        if monsters2.B24layers == 0:
            monsters2.B24layers = 1
            monsters2.Bdamage_bonus += 50
        elif monsters2.B24layers == 1:
            monsters2.B24layers = 0
            monsters2.Bdamage_bonus -= 50
            monsters2.Bmovement_speed += 100000
            monsters2.Bherocooldown += 2
            monsters2.B24layers2 += 1
    #百里守约被动
    if monsters2.Bhero == 23:
        if monsters2.B23layers < 5:
            monsters2.B23layers += 2
            if monsters2.B23layers > 5:
                monsters2.B23layers = 5
    # 司空震被动
    if monsters2.Bhero == 22:
        if monsters2.B22layers == 3:
            monsters2.B22layers = 0
            if monsters2.B22buff_end <= 0:
                monsters2.Bdamage_bonus += 105
            monsters2.B22buff_end = monsters2.game_turn + 4
            m = monsters2.Bmax_HP * 0.15
            m = round(m)
            monsters2.Bshield += m
            monsters2.Bmovement_speed += m
    # 虞姬被动
    if monsters2.Bhero == 21:
        if monsters2.B21layers == 0:
            monsters2.B21layers = 1
            monsters2.Bdamage_bonus -= 30
            monsters2.Bdamage_reduction += 70
    #镜被动
    if monsters2.Bhero == 18:
        monsters2.Bissuper_armor = 0
        monsters2.Bmovement_speed += 1000
    #元歌被动
    if monsters2.Bhero == 17:
        if monsters2.Bshield < 2000:
            monsters2.Bshield += 2000
    #关羽被动
    if monsters2.Bhero == 16:
        if monsters2.Bmovement_speed < 4000:
            monsters2.Bmovement_speed += 1600
    #诸葛被动
    if monsters2.Bhero == 15:
        monsters2.B15layers += 1
    #蒙恬被动
    if monsters2.Bhero == 14:
        if monsters2.B14layers < 4:
            monsters2.B14layers += 1
            monsters2.Bphysical_lifesteal += 5
            monsters2.Bdamage_bonus += 15
            monsters2.Bdamage_reduction += 13
    #澜被动
    if monsters2.Bhero == 12:
        m = monsters2.Bmovement_speed * 0.08
        m = round(m)
        monsters2.Bmovement_speed += m
    #木兰被动
    if monsters2.Bhero == 10:
        if monsters2.B10form == 1:
            if monsters2.B10heavy_layers < 2:
                monsters2.B10heavy_layers += 1
                bhero10_passive1(monsters2,monsters2.B10heavy_layers,monsters2.B10oldheavy_layers,monsters2.B10form,monsters2.B10old_form)
    #马可被动
    if monsters2.Bhero == 8:
        monsters2.B8layers = 0
    # 狂铁被动
    if monsters2.Bhero == 5:
        if monsters2.B5layers < 3:
            monsters2.B5layers += 1
        bhero5_passive(monsters2, monsters2.B5layers, monsters2.B5old_layers)
    # 典韦被动
    if monsters2.Bhero == 3:
        monsters2.Bphysical_attack += 55
    # 马超被动
    if monsters2.Bhero == 2:
        if monsters2.B2gun < 4:
            monsters2.B2gun += 1
            monsters2.AHP -= 50
    monsters2.game_turn += 1
    if monsters2.A81 == 1:
        m = monsters2.Amax_HP * 0.02
        m = round(m)
        monsters2.Aall81damage += m
        monsters2.AHP += m
    if monsters2.B81 == 1:
        m = monsters2.Bmax_HP * 0.02
        m = round(m)
        monsters2.Ball81damage += m
        monsters2.BHP += m
    if monsters2.Bherocooldown >= 1:
        monsters2.Bherocooldown -= 1
    if monsters2.Aherocooldown >= 1:
        monsters2.Aherocooldown -= 1
    skillcooldownturn(monsters2)
    settle_yao_star(monsters2)
    if monsters2.Aslice > 0:
        monsters2.Aslice -= 1
        if monsters2.Aslice == 0:
            a_slice_restore(monsters2)
    if monsters2.Bslice > 0:
        monsters2.Bslice -= 1
        if monsters2.Bslice == 0:
            b_slice_restore(monsters2)



#打开属性页面
def aopen_state(state:game_main):
    winsound.PlaySound(state.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    astate_window = tk.Toplevel(state.root)
    astate_window.geometry('600x400+200+200')
    astate_window.resizable(width=False, height=False)
    astate_window.title("A的属性界面")
    astate_frame = tk.Frame(astate_window, bg="#b28652", bd=3, relief="solid")
    astate_frame.pack(fill="both", expand=True)
    astate_label1 = tk.Label(astate_frame,text=f"英雄:{state.Ahero}",bg="#b28652", bd=3, relief="solid")
    astate_label1.place(x=5,y=5)
    astate_label2 = tk.Label(astate_frame,text=f"血量:{state.AHP}/{state.Amax_HP}",bg="#b28652", bd=3, relief="solid")
    astate_label2.place(x=5,y=35)
    astate_label3 = tk.Label(astate_frame, text=f"物理攻击:{state.Aphysical_attack}", bg="#b28652", bd=3, relief="solid")
    astate_label3.place(x=5, y=65)
    astate_label4 = tk.Label(astate_frame, text=f"物理防御:{state.Aphysical_defense}", bg="#b28652", bd=3,relief="solid")
    astate_label4.place(x=5, y=95)
    astate_label5 = tk.Label(astate_frame, text=f"暴击率:{state.Acritical_rate}%", bg="#b28652", bd=3,relief="solid")
    astate_label5.place(x=5, y=125)
    astate_label6 = tk.Label(astate_frame, text=f"暴击效果:{state.Acritical_damage}%", bg="#b28652", bd=3, relief="solid")
    astate_label6.place(x=5, y=155)
    astate_label7 = tk.Label(astate_frame, text=f"物理穿透:{state.Aphysical_penetration_percentage}%/{state.Aphysical_penetration_random_min}~{state.Aphysical_penetration_random_max}", bg="#b28652", bd=3,relief="solid")
    astate_label7.place(x=5, y=185)
    astate_label8 = tk.Label(astate_frame,text=f"伤害加成:{state.Adamage_bonus}%",bg="#b28652", bd=3, relief="solid")
    astate_label8.place(x=5, y=215)
    astate_label9 = tk.Label(astate_frame, text=f"物理吸血:{state.Aphysical_lifesteal}%", bg="#b28652", bd=3, relief="solid")
    astate_label9.place(x=5, y=245)
    astate_label10 = tk.Label(astate_frame, text=f"吸血加成:{state.Alifesteal_bonus}%", bg="#b28652", bd=3,relief="solid")
    astate_label10.place(x=5, y=275)
    astate_label11 = tk.Label(astate_frame, text=f"移速:{state.Amovement_speed}", bg="#b28652", bd=3,relief="solid")
    astate_label11.place(x=5, y=305)
    astate_label12 = tk.Label(astate_frame, text=f"移速加成:{state.Amovement_speed_bonus}%", bg="#b28652", bd=3, relief="solid")
    astate_label12.place(x=5, y=335)
    astate_label13 = tk.Label(astate_frame, text=f"伤害减免:{effective_dr(state.Adamage_reduction)}%", bg="#b28652", bd=3,relief="solid")
    astate_label13.place(x=5, y=365)
    astate_label14 = tk.Label(astate_frame, text=f"护盾值:{state.Ashield}", bg="#b28652", bd=3,relief="solid")
    astate_label14.place(x=165, y=5)
    astate_label15 = tk.Label(astate_frame, text=f"伤害格挡:{state.Adamage_block}", bg="#b28652", bd=3, relief="solid")
    astate_label15.place(x=165, y=35)
    astate_label16 = tk.Label(astate_frame, text=f"暴击减伤:{state.Acritical_reduction}%", bg="#b28652", bd=3, relief="solid")
    astate_label16.place(x=165, y=65)
    astate_label17 = tk.Label(astate_frame, text=f"治疗抑制:{state.Aheal_suppression}%", bg="#b28652", bd=3,relief="solid")
    astate_label17.place(x=165, y=95)
    astate_label18 = tk.Label(astate_frame, text=f"移速减免:{state.Amovement_speed_reduction}%/{state.Amovement_speed_value}", bg="#b28652", bd=3,relief="solid")
    astate_label18.place(x=165, y=125)
    astate_label19 = tk.Label(astate_frame, text=f"复活甲:{state.Aguardian_angel}",bg="#b28652", bd=3, relief="solid")
    astate_label19.place(x=165, y=155)
    astate_label20 = tk.Label(astate_frame, text=f"名刀:{state.Asaber}", bg="#b28652", bd=3, relief="solid")
    astate_label20.place(x=165, y=185)
    astate_label21 = tk.Label(astate_frame, text=f"马超存枪:{state.A2gun}", bg="#b28652", bd=3, relief="solid")
    astate_label21.place(x=165, y=215)
    astate_label22 = tk.Label(astate_frame, text=f"狂铁被动:{state.A5layers}", bg="#b28652", bd=3, relief="solid")
    astate_label22.place(x=165, y=245)
    astate_label23 = tk.Label(astate_frame, text=f"马可被动:{state.A8layers}", bg="#b28652", bd=3, relief="solid")
    astate_label23.place(x=165, y=275)
    astate_label24 = tk.Label(astate_frame, text=f"真伤被动:{state.Aistrue_damage}", bg="#b28652", bd=3, relief="solid")
    astate_label24.place(x=165, y=305)
    astate_label25 = tk.Label(astate_frame, text=f"木兰形态:{state.A10form}", bg="#b28652", bd=3, relief="solid")
    astate_label25.place(x=165, y=335)
    astate_label26 = tk.Label(astate_frame, text=f"木兰轻剑:{state.A10light_layers}，重剑{state.A10heavy_layers}", bg="#b28652", bd=3, relief="solid")
    astate_label26.place(x=165, y=365)
    astate_label27 = tk.Label(astate_frame, text=f"是否霸体:{state.Aissuper_armor}",bg="#b28652", bd=3, relief="solid")
    astate_label27.place(x=325, y=5)
    astate_label28 = tk.Label(astate_frame, text=f"蒙恬被动:{state.A14layers}", bg="#b28652", bd=3, relief="solid")
    astate_label28.place(x=325, y=35)
    astate_label29 = tk.Label(astate_frame, text=f"诸葛被动:{state.A15layers}", bg="#b28652", bd=3, relief="solid")
    astate_label29.place(x=325, y=65)
    astate_label30 = tk.Label(astate_frame, text=f"虞姬蓄力:{state.A21layers}", bg="#b28652", bd=3, relief="solid")
    astate_label30.place(x=325, y=95)
    astate_label31 = tk.Label(astate_frame, text=f"司空震被动:{state.A22layers}", bg="#b28652", bd=3, relief="solid")
    astate_label31.place(x=325, y=125)
    astate_label32 = tk.Label(astate_frame, text=f"百里守约被动:{state.A23layers}", bg="#b28652", bd=3, relief="solid")
    astate_label32.place(x=325, y=155)
    astate_label33 = tk.Label(astate_frame, text=f"公孙离被动:{state.A24layers}", bg="#b28652", bd=3, relief="solid")
    astate_label33.place(x=325, y=185)
    astate_label34 = tk.Label(astate_frame, text=f"公孙离被动2:{state.A24layers2}", bg="#b28652", bd=3, relief="solid")
    astate_label34.place(x=325, y=215)
    astate_label35 = tk.Label(astate_frame, text=f"达摩被动:{state.A25layers}", bg="#b28652", bd=3, relief="solid")
    astate_label35.place(x=325, y=245)
    astate_label36 = tk.Label(astate_frame, text=f"白起被动:{state.A26layers}", bg="#b28652", bd=3, relief="solid")
    astate_label36.place(x=325, y=275)
    astate_label37 = tk.Label(astate_frame, text=f"老虎被动:形态{state.A27layers}/被动{state.A27layers2}/强化a{state.A27layers3}", bg="#b28652", bd=3, relief="solid")
    astate_label37.place(x=325, y=305)
    astate_label38 = tk.Label(astate_frame,text=f"橘右京被动:{state.A28layers}",bg="#b28652", bd=3, relief="solid")
    astate_label38.place(x=325, y=335)
    astate_label39 = tk.Label(astate_frame, text=f"杨戬被动:{state.A32layers}", bg="#b28652", bd=3, relief="solid")
    astate_label39.place(x=325, y=365)
    astate_label40 = tk.Label(astate_frame, text=f"耀被动:{state.A33layers}", bg="#b28652", bd=3, relief="solid")
    astate_label40.place(x=485, y=5)
    astate_label41 = tk.Label(astate_frame, text=f"暴烈被动:{state.A40layers}", bg="#b28652", bd=3, relief="solid")
    astate_label41.place(x=485, y=35)
    astate_label42 = tk.Label(astate_frame, text=f"不祥征兆被动:{state.A44layers}", bg="#b28652", bd=3, relief="solid")
    astate_label42.place(x=485, y=65)
    astate_label43 = tk.Label(astate_frame, text=f"宗师之力被动:{state.A45layers}", bg="#b28652", bd=3, relief="solid")
    astate_label43.place(x=485, y=95)
    astate_label44 = tk.Label(astate_frame, text=f"极寒风暴被动:{state.A53layers}", bg="#b28652", bd=3, relief="solid")
    astate_label44.place(x=485, y=125)
    astate_label45 = tk.Label(astate_frame, text=f"反噬被动:{state.A73layers}", bg="#b28652", bd=3, relief="solid")
    astate_label45.place(x=485, y=155)
    astate_label46 = tk.Label(astate_frame, text=f"回响被动:{state.A79layers}", bg="#b28652", bd=3, relief="solid")
    astate_label46.place(x=485, y=185)
    astate_label47 = tk.Label(astate_frame, text=f"回合:{state.game_turn}", bg="#b28652", bd=3, relief="solid")
    astate_label47.place(x=485, y=215)

def bopen_state(state:game_main):
    winsound.PlaySound(state.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    bstate_window = tk.Toplevel(state.root)
    bstate_window.geometry('600x400+200+200')
    bstate_window.resizable(width=False, height=False)
    bstate_window.title("B的属性界面")
    bstate_frame = tk.Frame(bstate_window, bg="#b28652", bd=3, relief="solid")
    bstate_frame.pack(fill="both", expand=True)
    bstate_label1 = tk.Label(bstate_frame, text=f"英雄:{state.Bhero}", bg="#b28652", bd=3, relief="solid")
    bstate_label1.place(x=5, y=5)
    bstate_label2 = tk.Label(bstate_frame, text=f"血量:{state.BHP}/{state.Bmax_HP}", bg="#b28652", bd=3, relief="solid")
    bstate_label2.place(x=5, y=35)
    bstate_label3 = tk.Label(bstate_frame, text=f"物理攻击:{state.Bphysical_attack}", bg="#b28652", bd=3,relief="solid")
    bstate_label3.place(x=5, y=65)
    bstate_label4 = tk.Label(bstate_frame, text=f"物理防御:{state.Bphysical_defense}", bg="#b28652", bd=3,relief="solid")
    bstate_label4.place(x=5, y=95)
    bstate_label5 = tk.Label(bstate_frame, text=f"暴击率:{state.Bcritical_rate}%", bg="#b28652", bd=3, relief="solid")
    bstate_label5.place(x=5, y=125)
    bstate_label6 = tk.Label(bstate_frame, text=f"暴击效果:{state.Bcritical_damage}%", bg="#b28652", bd=3,relief="solid")
    bstate_label6.place(x=5, y=155)
    bstate_label7 = tk.Label(bstate_frame,text=f"物理穿透:{state.Bphysical_penetration_percentage}%/{state.Bphysical_penetration_random_min}~{state.Bphysical_penetration_random_max}",bg="#b28652", bd=3, relief="solid")
    bstate_label7.place(x=5, y=185)
    bstate_label8 = tk.Label(bstate_frame, text=f"伤害加成:{state.Bdamage_bonus}%", bg="#b28652", bd=3, relief="solid")
    bstate_label8.place(x=5, y=215)
    bstate_label9 = tk.Label(bstate_frame, text=f"物理吸血:{state.Bphysical_lifesteal}%", bg="#b28652", bd=3,relief="solid")
    bstate_label9.place(x=5, y=245)
    bstate_label10 = tk.Label(bstate_frame, text=f"吸血加成:{state.Blifesteal_bonus}%", bg="#b28652", bd=3,relief="solid")
    bstate_label10.place(x=5, y=275)
    bstate_label11 = tk.Label(bstate_frame, text=f"移速:{state.Bmovement_speed}", bg="#b28652", bd=3, relief="solid")
    bstate_label11.place(x=5, y=305)
    bstate_label12 = tk.Label(bstate_frame, text=f"移速加成:{state.Bmovement_speed_bonus}%", bg="#b28652", bd=3,relief="solid")
    bstate_label12.place(x=5, y=335)
    bstate_label13 = tk.Label(bstate_frame, text=f"伤害减免:{effective_dr(state.Bdamage_reduction)}%", bg="#b28652", bd=3,relief="solid")
    bstate_label13.place(x=5, y=365)
    bstate_label14 = tk.Label(bstate_frame, text=f"护盾值:{state.Bshield}", bg="#b28652", bd=3, relief="solid")
    bstate_label14.place(x=165, y=5)
    bstate_label15 = tk.Label(bstate_frame, text=f"伤害格挡:{state.Bdamage_block}", bg="#b28652", bd=3, relief="solid")
    bstate_label15.place(x=165, y=35)
    bstate_label16 = tk.Label(bstate_frame, text=f"暴击减伤:{state.Bcritical_reduction}%", bg="#b28652", bd=3,relief="solid")
    bstate_label16.place(x=165, y=65)
    bstate_label17 = tk.Label(bstate_frame, text=f"治疗抑制:{state.Bheal_suppression}%", bg="#b28652", bd=3,relief="solid")
    bstate_label17.place(x=165, y=95)
    bstate_label18 = tk.Label(bstate_frame, text=f"移速减免:{state.Bmovement_speed_reduction}%/{state.Bmovement_speed_value}",bg="#b28652", bd=3, relief="solid")
    bstate_label18.place(x=165, y=125)
    bstate_label19 = tk.Label(bstate_frame, text=f"复活甲:{state.Bguardian_angel}", bg="#b28652", bd=3, relief="solid")
    bstate_label19.place(x=165, y=155)
    bstate_label20 = tk.Label(bstate_frame, text=f"名刀:{state.Bsaber}", bg="#b28652", bd=3, relief="solid")
    bstate_label20.place(x=165, y=185)
    bstate_label21 = tk.Label(bstate_frame, text=f"马超存枪:{state.B2gun}", bg="#b28652", bd=3, relief="solid")
    bstate_label21.place(x=165, y=215)
    bstate_label22 = tk.Label(bstate_frame, text=f"狂铁被动:{state.B5layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label22.place(x=165, y=245)
    bstate_label23 = tk.Label(bstate_frame, text=f"马可被动:{state.B8layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label23.place(x=165, y=275)
    bstate_label24 = tk.Label(bstate_frame, text=f"真伤被动:{state.Bistrue_damage}", bg="#b28652", bd=3, relief="solid")
    bstate_label24.place(x=165, y=305)
    bstate_label25 = tk.Label(bstate_frame, text=f"木兰形态:{state.B10form}", bg="#b28652", bd=3, relief="solid")
    bstate_label25.place(x=165, y=335)
    bstate_label26 = tk.Label(bstate_frame, text=f"木兰轻剑:{state.B10light_layers}，重剑{state.B10heavy_layers}",bg="#b28652", bd=3, relief="solid")
    bstate_label26.place(x=165, y=365)
    bstate_label27 = tk.Label(bstate_frame, text=f"是否霸体:{state.Bissuper_armor}", bg="#b28652", bd=3, relief="solid")
    bstate_label27.place(x=325, y=5)
    bstate_label28 = tk.Label(bstate_frame, text=f"蒙恬被动:{state.B14layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label28.place(x=325, y=35)
    bstate_label29 = tk.Label(bstate_frame, text=f"诸葛被动:{state.B15layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label29.place(x=325, y=65)
    bstate_label30 = tk.Label(bstate_frame, text=f"虞姬蓄力:{state.B21layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label30.place(x=325, y=95)
    bstate_label31 = tk.Label(bstate_frame, text=f"司空震被动:{state.B22layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label31.place(x=325, y=125)
    bstate_label32 = tk.Label(bstate_frame, text=f"百里守约被动:{state.B23layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label32.place(x=325, y=155)
    bstate_label33 = tk.Label(bstate_frame, text=f"公孙离被动:{state.B24layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label33.place(x=325, y=185)
    bstate_label34 = tk.Label(bstate_frame, text=f"公孙离被动2:{state.B24layers2}", bg="#b28652", bd=3, relief="solid")
    bstate_label34.place(x=325, y=215)
    bstate_label35 = tk.Label(bstate_frame, text=f"达摩被动:{state.B25layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label35.place(x=325, y=245)
    bstate_label36 = tk.Label(bstate_frame, text=f"白起被动:{state.B26layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label36.place(x=325, y=275)
    bstate_label37 = tk.Label(bstate_frame,text=f"老虎被动:形态{state.B27layers}/被动{state.B27layers2}/强化a{state.B27layers3}",bg="#b28652", bd=3, relief="solid")
    bstate_label37.place(x=325, y=305)
    bstate_label38 = tk.Label(bstate_frame, text=f"橘右京被动:{state.B28layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label38.place(x=325, y=335)
    bstate_label39 = tk.Label(bstate_frame, text=f"杨戬被动:{state.B32layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label39.place(x=325, y=365)
    bstate_label40 = tk.Label(bstate_frame, text=f"耀被动:{state.B33layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label40.place(x=485, y=5)
    bstate_label41 = tk.Label(bstate_frame, text=f"暴烈被动:{state.B40layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label41.place(x=485, y=35)
    bstate_label42 = tk.Label(bstate_frame, text=f"不祥征兆被动:{state.B44layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label42.place(x=485, y=65)
    bstate_label43 = tk.Label(bstate_frame, text=f"宗师之力被动:{state.B45layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label43.place(x=485, y=95)
    bstate_label44 = tk.Label(bstate_frame, text=f"极寒风暴被动:{state.B53layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label44.place(x=485, y=125)
    bstate_label45 = tk.Label(bstate_frame, text=f"反噬被动:{state.B73layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label45.place(x=485, y=155)
    bstate_label46 = tk.Label(bstate_frame, text=f"回响被动:{state.B79layers}", bg="#b28652", bd=3, relief="solid")
    bstate_label46.place(x=485, y=185)
    bstate_label47 = tk.Label(bstate_frame, text=f"回合:{state.game_turn}", bg="#b28652", bd=3, relief="solid")
    bstate_label47.place(x=485, y=215)

#主动技能翻页
def aturnleft_page(page1:game_main):
    winsound.PlaySound(page1.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    if page1.aactive_equipment_page > 0:
        page1.aactive_equipment_page -= 1
def aturnright_page(page1:game_main):
    winsound.PlaySound(page1.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    if page1.aactive_equipment_page < 1:
        page1.aactive_equipment_page += 1
def bturnleft_page(page2: game_main):
    winsound.PlaySound(page2.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    if page2.bactive_equipment_page > 0:
        page2.bactive_equipment_page -= 1
def bturnright_page(page2: game_main):
    winsound.PlaySound(page2.sound_path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    if page2.bactive_equipment_page < 1:
        page2.bactive_equipment_page += 1

"""AAAAAAAA"""
def ahero10_passive1(passive:game_main,a10heavy_layers,old_a10heavy,a10form,old_a10form):
    if a10heavy_layers == 1 and a10form == 1:
        if a10heavy_layers != old_a10heavy or a10form != old_a10form:
            passive.Adamage_bonus += 60
            passive.A10oldheavy_layers = passive.A10heavy_layers
            passive.A10old_form = passive.A10form
    if a10heavy_layers == 2 and a10form == 1:
        if a10heavy_layers != old_a10heavy or a10form != old_a10form:
            passive.Adamage_bonus += 60
            passive.A10oldheavy_layers = passive.A10heavy_layers
            passive.A10old_form = passive.A10form
    elif a10heavy_layers == 0 or a10form == 0:
        if a10heavy_layers != old_a10heavy or a10form != old_a10form:
            if old_a10heavy == 1:
                passive.Adamage_bonus -= 60
            if old_a10heavy == 2:
                passive.Adamage_bonus -= 120
            passive.A10oldheavy_layers = passive.A10heavy_layers
            passive.A10old_form = passive.A10form



def ahero10_passive(passive:game_main,a10form,old_a10form):
    if a10form == 1:
        if a10form != old_a10form:
            passive.Adamage_reduction += 45
            passive.Aissuper_armor = 1
            passive.Acritical_rate -= 50
            passive.Amovement_speed -= 2000
            passive.A10old_form = passive.A10form
    elif a10form == 0:
        if a10form != old_a10form:
            if old_a10form == 1:
                passive.Adamage_reduction -= 45
                passive.Aissuper_armor = 0
                passive.Acritical_rate += 50
                passive.Amovement_speed += 2000
            passive.A10old_form = passive.A10form

def ahero9_passive(passive:game_main,a9layers,old_a9layers):
    if a9layers == 1:
        if a9layers != old_a9layers:
            passive.Aphysical_lifesteal += 10
            passive.A9old_layers = passive.A9layers
    elif a9layers == 0:
        if a9layers != old_a9layers:
            if old_a9layers == 1:
                passive.Aphysical_lifesteal -= 10
            passive.A9old_layers = passive.A9layers


def ahero5_passive(passive:game_main,a5layers,old_a5layers):
    if a5layers == 1:
        if a5layers != old_a5layers:
            passive.Acritical_rate += 15
            passive.Adamage_bonus += 45
            passive.Alifesteal_bonus += 60
            passive.A5old_layers = passive.A5layers

    elif a5layers == 2:
        if a5layers != old_a5layers:
            passive.Acritical_rate -= 15
            passive.Adamage_bonus -= 45
            passive.Alifesteal_bonus -= 60
            passive.Acritical_rate += 30
            passive.Adamage_bonus += 90
            passive.A5old_layers = passive.A5layers

    elif a5layers == 3:
        if a5layers != old_a5layers:
            passive.Acritical_rate -= 30
            passive.Adamage_bonus -= 90
            passive.Adamage_bonus += 135
            passive.Acritical_rate += 45
            passive.A5old_layers = passive.A5layers

    elif a5layers == 0:
        if a5layers != old_a5layers:
            if old_a5layers == 1:
                passive.Acritical_rate -= 15
                passive.Adamage_bonus -= 45
                passive.Alifesteal_bonus -= 60
            elif old_a5layers == 2:
                passive.Acritical_rate -= 30
                passive.Adamage_bonus -= 90
            elif old_a5layers == 3:
                passive.Adamage_bonus -= 135
                passive.Acritical_rate -= 45
            passive.A5old_layers = passive.A5layers

"""BBBBBBB"""

def bhero10_passive1(passive:game_main,b10heavy_layers,old_b10heavy,b10form,old_b10form):
    if b10heavy_layers == 1 and b10form == 1:
        if b10heavy_layers != old_b10heavy or b10form != old_b10form:
            passive.Bdamage_bonus += 60
            passive.B10oldheavy_layers = passive.B10heavy_layers
            passive.B10old_form = passive.B10form
    if b10heavy_layers == 2 and b10form == 1:
        if b10heavy_layers != old_b10heavy or b10form != old_b10form:
            passive.Bdamage_bonus += 60
            passive.B10oldheavy_layers = passive.B10heavy_layers
            passive.B10old_form = passive.B10form
    elif b10heavy_layers == 0 or b10form == 0:
        if b10heavy_layers != old_b10heavy or b10form != old_b10form:
            if old_b10heavy == 1:
                passive.Bdamage_bonus -= 60
            if old_b10heavy == 2:
                passive.Bdamage_bonus -= 120
            passive.B10oldheavy_layers = passive.B10heavy_layers
            passive.B10old_form = passive.B10form


def bhero10_passive(passive:game_main,b10form,old_b10form):
    if b10form == 1:
        if b10form != old_b10form:
            passive.Bdamage_reduction += 45
            passive.Bissuper_armor = 1
            passive.Bcritical_rate -= 50
            passive.Bmovement_speed -= 2000
            passive.B10old_form = passive.B10form
    elif b10form == 0:
        if b10form != old_b10form:
            if old_b10form == 1:
                passive.Bdamage_reduction -= 45
                passive.Bissuper_armor = 0
                passive.Bcritical_rate += 50
                passive.Bmovement_speed += 2000
            passive.B10old_form = passive.B10form

def bhero9_passive(passive:game_main,b9layers,old_b9layers):
    if b9layers == 1:
        if b9layers != old_b9layers:
            passive.Bphysical_lifesteal += 10
            passive.B9old_layers = passive.B9layers
    elif b9layers == 0:
        if b9layers != old_b9layers:
            if old_b9layers == 1:
                passive.Bphysical_lifesteal -= 10
            passive.B9old_layers = passive.B9layers

def bhero5_passive(passive:game_main,b5layers,old_b5layers):
    if b5layers == 1:
        if b5layers != old_b5layers:
            passive.Bcritical_rate += 15
            passive.Bdamage_bonus += 45
            passive.Blifesteal_bonus += 60
            passive.B5old_layers = passive.B5layers

    elif b5layers == 2:
        if b5layers != old_b5layers:
            passive.Bcritical_rate -= 15
            passive.Bdamage_bonus -= 45
            passive.Blifesteal_bonus -= 60
            passive.Bcritical_rate += 30
            passive.Bdamage_bonus += 90
            passive.B5old_layers = passive.B5layers

    elif b5layers == 3:
        if b5layers != old_b5layers:
            passive.Bcritical_rate -= 30
            passive.Bdamage_bonus -= 90
            passive.Bdamage_bonus += 135
            passive.Bcritical_rate += 45
            passive.B5old_layers = passive.B5layers

    elif b5layers == 0:
        if b5layers != old_b5layers:
            if old_b5layers == 1:
                passive.Bcritical_rate -= 15
                passive.Bdamage_bonus -= 45
                passive.Blifesteal_bonus -= 60
            elif old_b5layers == 2:
                passive.Bcritical_rate -= 30
                passive.Bdamage_bonus -= 90
            elif old_b5layers == 3:
                passive.Bdamage_bonus -= 135
                passive.Bcritical_rate -= 45
            passive.B5old_layers = passive.B5layers


def game_check(check:game_main):

    #狂暴
    if check.A83layers > 0 and check.A83layers <= check.game_turn:
        check.A83layers = 0
        check.Adamage_bonus -= 60
    if check.B83layers > 0 and check.B83layers <= check.game_turn:
        check.B83layers = 0
        check.Bdamage_bonus -= 60
    # 回响之杖
    if check.A79layers > 0 and check.A79layers <= check.game_turn:
        check.A79layers = -1
        check.BHP -= 300
        check.Aall79damage += 300
        check.Bphysical_defense -= 150
        check.Bdamage_reduction -= 3
    if check.B79layers > 0 and check.B79layers <= check.game_turn:
        check.B79layers = -1
        check.AHP -= 300
        check.Ball79damage += 300
        check.Aphysical_defense -= 150
        check.Adamage_reduction -= 3
    # 减抗石
    if check.A72layers > 0 and check.A72layers <= check.game_turn:
        check.A72layers = 0
        check.Bphysical_defense += 500
    if check.B72layers > 0 and check.B72layers <= check.game_turn:
        check.B72layers = 0
        check.Aphysical_defense += 500
    #司空震 105% 增伤 3 回合到期 & 开大 12 回合恢复物防
    if check.A22buff_end > 0 and check.A22buff_end <= check.game_turn:
        check.A22buff_end = 0
        check.Adamage_bonus -= 105
    if check.B22buff_end > 0 and check.B22buff_end <= check.game_turn:
        check.B22buff_end = 0
        check.Bdamage_bonus -= 105
    if check.A22big > 0 and check.A22big <= check.game_turn:
        check.A22big = 0
        check.Aphysical_defense += check.A22def_drop
        check.A22def_drop = 0
    if check.B22big > 0 and check.B22big <= check.game_turn:
        check.B22big = 0
        check.Bphysical_defense += check.B22def_drop
        check.B22def_drop = 0
    # 执行名刀被动
    if check.Asaber >= 1 and check.AHP <= 0:
        check.Asaber -= 1
        check.AHP = 1

    if check.Bsaber >= 1 and check.BHP <= 0:
        check.Bsaber -= 1
        check.BHP = 1

    #反击荣耀
    if check.A68 == 1 and check.game_turn <= 10 and check.A68layers == 0:
        check.A68layers = 1
        check.Adamage_reduction += 40
    if check.A68 == 1 and 10 < check.game_turn <= 20 and check.A68layers == 1:
        check.A68layers = 2
        check.Adamage_reduction -= 20
        check.Acritical_reduction += 5
    if check.A68 == 1 and check.game_turn > 20 and check.A68layers == 2:
        check.A68layers = 3
        check.Adamage_reduction -= 20
        check.Acritical_reduction -= 5

    if check.B68 == 1 and check.game_turn <= 10 and check.B68layers == 0:
        check.B68layers = 1
        check.Bdamage_reduction += 40
    if check.B68 == 1 and 10 < check.game_turn <= 20 and check.B68layers == 1:
        check.B68layers = 2
        check.Bdamage_reduction -= 20
        check.Bcritical_reduction += 5
    if check.B68 == 1 and check.game_turn > 20 and check.B68layers == 2:
        check.B68layers = 3
        check.Bdamage_reduction -= 20
        check.Bcritical_reduction -= 5

    #疾跑
    if check.A65layers > 0 and check.A65layers <= check.game_turn:
        check.A65layers = 0
        check.Amovement_speed -= 8000
    if check.B65layers > 0 and check.B65layers <= check.game_turn:
        check.B65layers = 0
        check.Bmovement_speed -= 8000
    #极寒风暴
    if check.A53 == 1:
        if check.A53oldlayers != check.A53layers:
            check.Bphysical_defense += check.A53physical_defense
            check.Bmovement_speed += check.A53movement_speed

            m = check.Bphysical_defense * (check.A53layers * 0.12)
            m = round(m)
            check.A53physical_defense = m
            m = check.Bmovement_speed * (check.A53layers * 0.12)
            m = round(m)
            check.A53movement_speed = m

            check.Bphysical_defense -= check.A53physical_defense
            check.Bmovement_speed -= check.A53movement_speed
            check.A53oldlayers = check.A53layers
    if check.B53 == 1:
        if check.B53oldlayers != check.B53layers:
            check.Aphysical_defense += check.B53physical_defense
            check.Amovement_speed += check.B53movement_speed

            m = check.Aphysical_defense * (check.B53layers * 0.12)
            m = round(m)
            check.B53physical_defense = m
            m = check.Amovement_speed * (check.B53layers * 0.12)
            m = round(m)
            check.B53movement_speed = m

            check.Aphysical_defense -= check.B53physical_defense
            check.Amovement_speed -= check.B53movement_speed
            check.B53oldlayers = check.B53layers
    # 晕眩
    if check.A52layers > 0 and check.A52layers <= check.game_turn:
        check.A52layers = 0
        release_speed_cc(check, "B")
    if check.B52layers > 0 and check.B52layers <= check.game_turn:
        check.B52layers = 0
        release_speed_cc(check, "A")

    # 弱化
    if check.A51layers > 0 and check.A51layers <= check.game_turn:
        check.A51layers = 0
        check.Adamage_reduction -= 25
    if check.B51layers > 0 and check.B51layers <= check.game_turn:
        check.B51layers = 0
        check.Bdamage_reduction -= 25
    #苍穹
    if check.A50layers > 0 and check.A50layers <= check.game_turn:
        check.A50layers = 0
        check.Adamage_reduction -= 35
    if check.B50layers > 0 and check.B50layers <= check.game_turn:
        check.B50layers = 0
        check.Bdamage_reduction -= 35
    # 不死鸟之眼
    if check.A49 == 1:
        if check.A49oldHP != check.AHP:
            check.Alifesteal_bonus -= check.A49lifesteal_bonus
            check.A49lifesteal_bonus = 100 * ((check.Amax_HP - check.AHP) / check.Amax_HP)
            check.A49lifesteal_bonus = round(check.A49lifesteal_bonus)
            check.Alifesteal_bonus += check.A49lifesteal_bonus
            check.A49oldHP = check.AHP
    if check.B49 == 1:
        if check.B49oldHP != check.BHP:
            check.Blifesteal_bonus -= check.B49lifesteal_bonus
            check.B49lifesteal_bonus = 100 * ((check.Bmax_HP - check.BHP) / check.Bmax_HP)
            check.B49lifesteal_bonus = round(check.B49lifesteal_bonus)
            check.Blifesteal_bonus += check.B49lifesteal_bonus
            check.B49oldHP = check.BHP
    #血地攻杀
    if check.A46 == 1:
        if check.A46oldHP != check.AHP:
            check.Aphysical_attack -= check.A46physical_attack
            check.A46physical_attack = 800 * ((check.Amax_HP - check.AHP) / check.Amax_HP)
            check.A46physical_attack = round(check.A46physical_attack)
            check.Aphysical_attack += check.A46physical_attack
            check.A46oldHP = check.AHP
    if check.B46 == 1:
        if check.B46oldHP != check.BHP:
            check.Bphysical_attack -= check.B46physical_attack
            check.B46physical_attack = 800 * ((check.Bmax_HP - check.BHP) / check.Bmax_HP)
            check.B46physical_attack = round(check.B46physical_attack)
            check.Bphysical_attack += check.B46physical_attack
            check.B46oldHP = check.BHP
    #暴烈
    if check.A40 == 1:
        if check.A40oldlayers != check.A40layers:
            check.Adamage_bonus -= check.A40damage_bonus
            check.Amovement_speed_bonus -= check.A40movement_speed_bonus
            check.A40damage_bonus = check.A40layers * 3
            check.A40movement_speed_bonus = check.A40layers * 1
            check.Adamage_bonus += check.A40damage_bonus
            check.Amovement_speed_bonus += check.A40movement_speed_bonus
            check.A40oldlayers = check.A40layers
    if check.B40 == 1:
        if check.B40oldlayers != check.B40layers:
            check.Bdamage_bonus -= check.B40damage_bonus
            check.Bmovement_speed_bonus -= check.B40movement_speed_bonus
            check.B40damage_bonus = check.B40layers * 3
            check.B40movement_speed_bonus = check.B40layers * 1
            check.Bdamage_bonus += check.B40damage_bonus
            check.Bmovement_speed_bonus += check.B40movement_speed_bonus
            check.B40oldlayers = check.B40layers
    #破军
    m = 0
    for i in check.Aequipment_list:
        if i == 38:
            if check.BHP / check.Bmax_HP <= 0.5 and check.A38layers == 0:
                check.A38layers = 1
                check.Adamage_bonus += 30
            elif check.BHP / check.Bmax_HP > 0.5 and check.A38layers == 1:
                check.A38layers = 0
                check.Adamage_bonus -= 30
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 38:
            if check.AHP / check.Amax_HP <= 0.5 and check.B38layers == 0:
                check.B38layers = 1
                check.Bdamage_bonus += 30
            elif check.AHP / check.Amax_HP > 0.5 and check.B38layers == 1:
                check.B38layers = 0
                check.Bdamage_bonus -= 30
        m += 1
    #执行杨戬被动
    if check.A32layers2 == 1 and check.A32layers3 > 0 and check.A32layers3 <= check.game_turn:
        check.A32layers2 = 0
        check.Aphysical_attack -= check.A32physical_attack
        check.Aphysical_defense -= check.A32physical_defense
        check.Aissuper_armor = 0
        check.Aphysical_penetration_percentage -= 25
    if check.B32layers2 == 1 and check.B32layers3 > 0 and check.B32layers3 <= check.game_turn:
        check.B32layers2 = 0
        check.Bphysical_attack -= check.B32physical_attack
        check.Bphysical_defense -= check.B32physical_defense
        check.Bissuper_armor = 0
        check.Bphysical_penetration_percentage -= 25
    #执行玄策被动
    if check.A31layers4 > 0 and check.A31layers4 <= check.game_turn:
        check.Acritical_rate -= 100
        check.Aphysical_penetration_percentage -= 35
        check.A31layers4 = 0
        release_speed_cc(check, "B")
    if check.B31layers4 > 0 and check.B31layers4 <= check.game_turn:
        check.Bcritical_rate -= 100
        check.Bphysical_penetration_percentage -= 35
        check.B31layers4 = 0
        release_speed_cc(check, "A")
    #执行复活被动
    if check.Aguardian_angel >= 1 and check.AHP <= 0:
        check.Aguardian_angel -= 1
        m = check.Amax_HP / 2
        m = round(m)
        check.AHP = m
        if check.Ahero == 30:
            check.Ashield += 700
            check.AHP += 1200
            check.Aphysical_attack += 50
            check.Aphysical_defense += 100
    if check.Bguardian_angel >= 1 and check.BHP <= 0:
        check.Bguardian_angel -= 1
        m = check.Bmax_HP / 2
        m = round(m)
        check.BHP = m
        if check.Bhero == 30:
            check.Bshield += 700
            check.BHP += 1200
            check.Bphysical_attack += 50
            check.Bphysical_defense += 100

    #执行伽罗被动
    if check.Ahero == 29:
        if check.A29layers == 0 and check.Bshield == 0:
            check.A29layers = 1
            check.Acritical_rate += 50
        elif check.A29layers == 1 and check.Bshield > 0:
            check.A29layers = 0
            check.Acritical_rate -= 50
        if check.A29layers2 > 0 and check.A29layers2 <= check.game_turn:
            check.Acritical_rate -= 100
            check.Adamage_reduction -= 30
            check.A29layers2 = 0
    if check.Bhero == 29:
        if check.B29layers == 0 and check.Ashield == 0:
            check.B29layers = 1
            check.Bcritical_rate += 50
        elif check.B29layers == 1 and check.Ashield > 0:
            check.B29layers = 0
            check.Bcritical_rate -= 50
        if check.B29layers2 > 0 and check.B29layers2 <= check.game_turn:
            check.Bcritical_rate -= 100
            check.Bdamage_reduction -= 30
            check.B29layers2 = 0

    #执行白起被动
    if check.Ahero == 26:
        if check.A26oldlayers != check.A26layers:
            check.Aphysical_lifesteal -= check.A26physical_lifesteal
            check.Adamage_reduction -= check.A26damage_reduction
            check.Adamage_block -= check.A26damage_block
            check.Alifesteal_bonus -= check.A26lifesteal_bonus

            check.A26physical_lifesteal = check.A26layers * 1
            check.A26damage_reduction = check.A26layers * 5
            check.A26damage_block = check.A26layers * 18
            check.A26lifesteal_bonus = check.A26layers * 8

            check.Aphysical_lifesteal += check.A26physical_lifesteal
            check.Adamage_reduction += check.A26damage_reduction
            check.Adamage_block += check.A26damage_block
            check.Alifesteal_bonus += check.A26lifesteal_bonus
            check.A26oldlayers = check.A26layers
    if check.Bhero == 26:
        if check.B26oldlayers != check.B26layers:
            check.Bphysical_lifesteal -= check.B26physical_lifesteal
            check.Bdamage_reduction -= check.B26damage_reduction
            check.Bdamage_block -= check.B26damage_block
            check.Blifesteal_bonus -= check.B26lifesteal_bonus

            check.B26physical_lifesteal = check.B26layers * 1
            check.B26damage_reduction = check.B26layers * 5
            check.B26damage_block = check.B26layers * 18
            check.B26lifesteal_bonus = check.B26layers * 8

            check.Bphysical_lifesteal += check.B26physical_lifesteal
            check.Bdamage_reduction += check.B26damage_reduction
            check.Bdamage_block += check.B26damage_block
            check.Blifesteal_bonus += check.B26lifesteal_bonus
            check.B26oldlayers = check.B26layers
    #执行公孙离被动
    if check.Ahero == 24:
        if check.Amovement_speed >= 90000 and check.Aherocooldown == 0:
            check.Amovement_speed -= 100000
        if check.A24layers2 == 3:
            check.A24layers2 = 0
            random_penetrate = random.randint(check.Aphysical_penetration_random_min,check.Aphysical_penetration_random_max)
            eff_def = max(0, check.Bphysical_defense - random_penetrate)
            eff_dr = effective_dr(check.Bdamage_reduction)
            check.A24damage = (check.Aphysical_attack * 1.2 + check.Amovement_speed * 0.01) * (1 + check.Adamage_bonus * 0.01) * (1 - eff_def * (1 - check.Aphysical_penetration_percentage * 0.01) / (check.Bphysical_defense + 602)) * (1 - eff_dr * 0.01) - check.Bdamage_block
            check.A24damage = max(0, round(check.A24damage))
            m = check.Amovement_speed * 0.035 + 100
            m = round(m)
            check.AHP += m
            if check.Bshield == 0:
                check.BHP -= check.A24damage
            elif check.A24damage >= check.Bshield:
                check.BHP -= check.A24damage - check.Bshield
                check.Bshield = 0
            elif check.A24damage <= check.Bshield:
                check.Bshield -= check.A24damage
    if check.Bhero == 24:
        if check.Bmovement_speed >= 90000 and check.Bherocooldown == 0:
            check.Bmovement_speed -= 100000
        if check.B24layers2 == 3:
            check.B24layers2 = 0
            random_penetrate = random.randint(check.Bphysical_penetration_random_min,check.Bphysical_penetration_random_max)
            eff_def = max(0, check.Aphysical_defense - random_penetrate)
            eff_dr = effective_dr(check.Adamage_reduction)
            check.B24damage = (check.Bphysical_attack * 1.2 + check.Bmovement_speed * 0.01) * (1 + check.Bdamage_bonus * 0.01) * (1 - eff_def * (1 - check.Bphysical_penetration_percentage * 0.01) / (check.Aphysical_defense + 602)) * (1 - eff_dr * 0.01) - check.Adamage_block
            check.B24damage = max(0, round(check.B24damage))
            m = check.Bmovement_speed * 0.035 + 100
            m = round(m)
            check.BHP += m
            if check.Ashield == 0:
                check.AHP -= check.B24damage
            elif check.B24damage >= check.Ashield:
                check.AHP -= check.B24damage - check.Ashield
                check.Ashield = 0
            elif check.B24damage <= check.Ashield:
                check.Ashield -= check.B24damage
    #执行百里守约被动
    if check.Ahero == 23:
        if check.A23oldlayers != check.A23layers:
            check.Aphysical_penetration_percentage -= check.A23oldlayers * 20
            check.Aphysical_penetration_percentage += check.A23layers * 20
            check.A23oldlayers = check.A23layers
    if check.Bhero == 23:
        if check.B23oldlayers != check.B23layers:
            check.Bphysical_penetration_percentage -= check.B23oldlayers * 20
            check.Bphysical_penetration_percentage += check.B23layers * 20
            check.B23oldlayers = check.B23layers
    #执行程咬金被动
    if check.Ahero == 20:
        if check.A20oldHP != check.AHP:
            check.Aphysical_attack -= check.A20physical_attack
            check.A20physical_attack = 1200 * ((check.Amax_HP - check.AHP) / check.Amax_HP)
            check.A20physical_attack = round(check.A20physical_attack)
            check.Aphysical_attack +=  check.A20physical_attack
            check.A20oldHP = check.AHP
    if check.Bhero == 20:
        if check.B20oldHP != check.BHP:
            check.Bphysical_attack -= check.B20physical_attack
            check.B20physical_attack = 1200 * ((check.Bmax_HP - check.BHP) / check.Bmax_HP)
            check.B20physical_attack = round(check.B20physical_attack)
            check.Bphysical_attack += check.B20physical_attack
            check.B20oldHP = check.BHP
    # 执行项羽被动
    if check.Ahero == 19:
        if check.A19layers == 0 and check.AHP / check.Amax_HP <= 0.5:
            check.A19layers = 1
            check.Adamage_bonus += 70
            check.Adamage_reduction += 55
        if check.A19layers == 1 and check.AHP / check.Amax_HP > 0.5:
            check.A19layers = 0
            check.Adamage_bonus -= 70
            check.Adamage_reduction -= 55
    if check.Bhero == 19:
        if check.B19layers == 0 and check.BHP / check.Bmax_HP <= 0.5:
            check.B19layers = 1
            check.Bdamage_bonus += 70
            check.Bdamage_reduction += 55
        if check.B19layers == 1 and check.BHP / check.Bmax_HP > 0.5:
            check.B19layers = 0
            check.Bdamage_bonus -= 70
            check.Bdamage_reduction -= 55
    #执行镜被动
    if check.Ahero == 18:
        if check.A18layers == 0 and check.Amovement_speed > 0:
            check.A18layers = 1
            check.Adamage_bonus += 80
            check.Adamage_reduction += 30
        if check.A18layers == 1 and check.Amovement_speed == 0:
            check.A18layers = 0
            check.Adamage_bonus -= 80
            check.Adamage_reduction -= 30
    if check.Bhero == 18:
        if check.B18layers == 0 and check.Bmovement_speed > 0:
            check.B18layers = 1
            check.Bdamage_bonus += 80
            check.Bdamage_reduction += 30
        if check.B18layers == 1 and check.Bmovement_speed == 0:
            check.B18layers = 0
            check.Bdamage_bonus -= 80
            check.Bdamage_reduction -= 30
    #执行元歌被动
    if check.Ahero == 17:
        if check.A17people == 0 and check.Ashield > 0:
            check.A17people = 1
            check.Adamage_bonus += 50
            check.Amovement_speed += 1800
        if check.A17people == 1 and check.Ashield == 0:
            check.A17people = 0
            check.Adamage_bonus -= 50
            check.Amovement_speed -= 1800
    if check.Bhero == 17:
        if check.B17people == 0 and check.Bshield > 0:
            check.B17people = 1
            check.Bdamage_bonus += 50
            check.Bmovement_speed += 1800
        if check.B17people == 1 and check.Bshield == 0:
            check.B17people = 0
            check.Bdamage_bonus -= 50
            check.Bmovement_speed -= 1800
    #执行关羽被动
    if check.Ahero == 16:
        if check.Amovement_speed >= 4000 and check.A16true == 0:
            check.A16true = 1
            check.Aphysical_attack += 300
            check.Adamage_bonus += 60
            check.Aphysical_penetration_percentage += 30
        elif check.Amovement_speed < 4000 and check.A16true == 1:
            check.A16true = 0
            check.Aphysical_attack -= 300
            check.Adamage_bonus -= 60
            check.Aphysical_penetration_percentage -= 30
    if check.Bhero == 16:
        if check.Bmovement_speed >= 4000 and check.B16true == 0:
            check.B16true = 1
            check.Bphysical_attack += 300
            check.Bdamage_bonus += 60
            check.Bphysical_penetration_percentage += 30
        elif check.Bmovement_speed < 4000 and check.B16true == 1:
            check.B16true = 0
            check.Bphysical_attack -= 300
            check.Bdamage_bonus -= 60
            check.Bphysical_penetration_percentage -= 30
    #执行赵云被动免伤
    if check.Ahero == 13:
        if check.A13oldHP != check.AHP:
            check.Adamage_reduction -= check.A13damage_reduction
            check.A13damage_reduction = 90 * ((check.Amax_HP - check.AHP) / check.Amax_HP)
            check.A13damage_reduction = round(check.A13damage_reduction)
            check.Adamage_reduction +=  check.A13damage_reduction
            check.A13oldHP = check.AHP
    if check.Bhero == 13:
        if check.B13oldHP != check.BHP:
            check.Bdamage_reduction -= check.B13damage_reduction
            check.B13damage_reduction = 90 * ((check.Bmax_HP - check.BHP) / check.Bmax_HP)
            check.B13damage_reduction = round(check.B13damage_reduction)
            check.Bdamage_reduction +=  check.B13damage_reduction
            check.B13oldHP = check.BHP
    # 防御超过下限回弹
    if check.Aphysical_defense < 1:
        check.Aphysical_defense = 1
    if check.Bphysical_defense < 1:
        check.Bphysical_defense = 1
    #诸葛被动超过8层回弹
    if check.A15layers > 8:
        check.A15layers = 8
    if check.B15layers > 8:
        check.B15layers = 8
    # 移速超过下限回弹
    if check.Amovement_speed < 0:
        check.Amovement_speed = 0
    if check.Bmovement_speed < 0:
        check.Bmovement_speed = 0
    # 免伤不原地截断累加字段，统一通过 effective_dr() 在结算和显示时钳位 0~90
    #血量超过上限回弹
    if check.AHP > check.Amax_HP:
        check.AHP = check.Amax_HP
    if check.BHP > check.Bmax_HP:
        check.BHP = check.Bmax_HP
    #血量显示标签
    check.alabel.config(text=f"血量:{check.AHP}")
    check.blabel.config(text=f"血量:{check.BHP}")
    #检查花木兰主动技能的显示
    if check.aactive_equipment_page == 0 and check.Ahero == 10 and check.Aherocooldown == 0:
        check.aten_hero_kill.place(x=0,y=0)
    else:
        check.aten_hero_kill.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 10 and check.Bherocooldown == 0:
        check.bten_hero_kill.place(x=0,y=0)
    else:
        check.bten_hero_kill.place(x=1000,y=1000)
    #执行孙尚香主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 11 and check.Aherocooldown == 0:
        check.aten_hero_kill2.place(x=99,y=0)
    else:
        check.aten_hero_kill2.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 11 and check.Bherocooldown == 0:
        check.bten_hero_kill2.place(x=99,y=0)
    else:
        check.bten_hero_kill2.place(x=1000,y=1000)
    #执行元歌主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 17 and check.Aherocooldown == 0:
        check.aten_hero_kill3.place(x=0,y=35)
    else:
        check.aten_hero_kill3.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 17 and check.Bherocooldown == 0:
        check.bten_hero_kill3.place(x=0,y=35)
    else:
        check.bten_hero_kill3.place(x=1000,y=1000)
    #执行司空震主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 22 and check.Aherocooldown == 0:
        check.aten_hero_kill4.place(x=99,y=35)
    else:
        check.aten_hero_kill4.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 22 and check.Bherocooldown == 0:
        check.bten_hero_kill4.place(x=99,y=35)
    else:
        check.bten_hero_kill4.place(x=1000,y=1000)
    #执行百里守约主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 23 and check.Aherocooldown == 0:
        check.aten_hero_kill5.place(x=0,y=70)
    else:
        check.aten_hero_kill5.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 23 and check.Bherocooldown == 0:
        check.bten_hero_kill5.place(x=0,y=70)
    else:
        check.bten_hero_kill5.place(x=1000,y=1000)
    #执行达摩主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 25 and check.Aherocooldown == 0:
        check.aten_hero_kill6.place(x=99,y=70)
    else:
        check.aten_hero_kill6.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 25 and check.Bherocooldown == 0:
        check.bten_hero_kill6.place(x=99,y=70)
    else:
        check.bten_hero_kill6.place(x=1000,y=1000)
    #执行伽罗主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 29 and check.Aherocooldown == 0:
        check.aten_hero_kill7.place(x=0,y=105)
    else:
        check.aten_hero_kill7.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 29 and check.Bherocooldown == 0:
        check.bten_hero_kill7.place(x=0,y=105)
    else:
        check.bten_hero_kill7.place(x=1000,y=1000)
    #执行百里玄策主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 31 and check.Aherocooldown == 0 and check.A31layers == 1:
        check.aten_hero_kill8.place(x=99,y=105)
    else:
        check.aten_hero_kill8.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 31 and check.Bherocooldown == 0 and check.B31layers == 1:
        check.bten_hero_kill8.place(x=99,y=105)
    else:
        check.bten_hero_kill8.place(x=1000,y=1000)
    #执行杨戬主动技能显示
    if check.aactive_equipment_page == 0 and check.Ahero == 32 and check.Aherocooldown == 0 and check.A32layers == 10:
        check.aten_hero_kill9.place(x=0,y=140)
    else:
        check.aten_hero_kill9.place(x=1000,y=1000)

    if check.bactive_equipment_page == 0 and check.Bhero == 32 and check.Bherocooldown == 0 and check.B32layers == 10:
        check.bten_hero_kill9.place(x=0,y=140)
    else:
        check.bten_hero_kill9.place(x=1000,y=1000)
    #执行老虎主动技能显示
    if check.aactive_equipment_page == 1 and check.Ahero == 27 and check.Aherocooldown == 0:
        check.aten_hero_kill17.place(x=0,y=105)
    else:
        check.aten_hero_kill17.place(x=1000,y=1000)

    if check.bactive_equipment_page == 1 and check.Bhero == 27 and check.Bherocooldown == 0:
        check.bten_hero_kill17.place(x=0,y=105)
    else:
        check.bten_hero_kill17.place(x=1000,y=1000)


    #执行苍穹主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 50:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 0:
                check.aten_hero_kill10.place(x=99, y=140)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 0:
                check.aten_hero_kill10.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 50:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 0:
                check.bten_hero_kill10.place(x=99, y=140)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 0:
                check.bten_hero_kill10.place(x=1000, y=1000)
        m += 1
    #执行弱化主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 51:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill11.place(x=0, y=0)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill11.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 51:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill11.place(x=0, y=0)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill11.place(x=1000, y=1000)
        m += 1
    #执行晕眩主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 52:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill12.place(x=99, y=0)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill12.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 52:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill12.place(x=99, y=0)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill12.place(x=1000, y=1000)
        m += 1
    #执行血手主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 60:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill13.place(x=0, y=35)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill13.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 60:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill13.place(x=0, y=35)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill13.place(x=1000, y=1000)
        m += 1
    #执行疾跑主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 65:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill14.place(x=99, y=35)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill14.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 65:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill14.place(x=99, y=35)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill14.place(x=1000, y=1000)
        m += 1
    #执行减抗石主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 72:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill15.place(x=0, y=70)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill15.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 72:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill15.place(x=0, y=70)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill15.place(x=1000, y=1000)
        m += 1
    #执行狂暴主动技能显示
    m = 0
    for i in check.Aequipment_list:
        if i == 83:
            if check.Askillcooldown[m] == 0 and check.aactive_equipment_page == 1:
                check.aten_hero_kill16.place(x=99, y=70)
            elif check.Askillcooldown[m] != 0 or check.aactive_equipment_page != 1:
                check.aten_hero_kill16.place(x=1000, y=1000)
        m += 1
    m = 0
    for i in check.Bequipment_list:
        if i == 83:
            if check.Bskillcooldown[m] == 0 and check.bactive_equipment_page == 1:
                check.bten_hero_kill16.place(x=99, y=70)
            elif check.Bskillcooldown[m] != 0 or check.bactive_equipment_page != 1:
                check.bten_hero_kill16.place(x=1000, y=1000)
        m += 1
    check.root.after(120,game_check,check)

#沉默效果
def a_slice(slice:game_main):
    if slice.Aissuper_armor == 0:
        slice.Aslice += 3
        apply_speed_cc(slice, "A")
        if slice.Ahero == 22:
            slice.A22layers = 0
        slice.amonsters_btn.place(x=1000,y=1000)
def a_slice_restore(slice:game_main):
    release_speed_cc(slice, "A")
    slice.amonsters_btn.place(x=10, y=45)

def b_slice(slice:game_main):
    if slice.Bissuper_armor == 0:
        slice.Bslice += 3
        apply_speed_cc(slice, "B")
        if slice.Bhero == 22:
            slice.B22layers = 0
        slice.bmonsters_btn.place(x=1000, y=1000)
def b_slice_restore(slice:game_main):
    release_speed_cc(slice, "B")
    slice.bmonsters_btn.place(x=310, y=45)

def skillcooldownturn(jj:game_main):
    v = 0
    for i in jj.Askillcooldown:
        if i >= 1:
            jj.Askillcooldown[v] -= 1
        v += 1
    v = 0
    for i in jj.Bskillcooldown:
        if i >= 1:
            jj.Bskillcooldown[v] -= 1
        v += 1