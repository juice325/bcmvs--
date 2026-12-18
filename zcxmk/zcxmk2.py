from __future__ import annotations
from typing import TYPE_CHECKING
from tkinter import messagebox

if TYPE_CHECKING:
    from bcmmain import game_main


# self.Aalldamage = 0  # 主伤害
# self.Aalllifesteal = 0  # 总吸血
# self.Aall42damage = 0  # 总末世
# self.Aall45damage = 0  # 总宗师
# self.Aall59damage = 0  # 总红莲
# self.Aall60damage = 0  # 总血手
# self.Aall61damage = 0  # 总烈火
#
# self.Aall63damage = 0  # 总破盾
# self.Aall64damage = 0  # 总野区精灵
# self.Aall79damage = 0  # 总回响之杖
#
# self.Aall2damage = 0  # 总马超
# self.Aall6damage = 0  # 总鲁班
# self.Aall8damage = 0  # 总马可
# self.Aall15damage = 0  # 总诸葛
# self.Aall21damage = 0  # 总虞姬
# self.Aall23damage = 0  # 总百里
# self.Aall24damage = 0  # 总公孙离
# self.Aall25damage = 0  # 总达摩
# self.Aall27damage = 0  # 总老虎
# self.Aall28damage = 0  # 总橘子
#
# self.Aall31damage = 0  # 总玄策
#
# self.Aall35damage = 0  # 总反甲
#
# self.Aall43damage = 0  # 总霸者
# self.Aall55damage = 0  # 总绝望
# self.Aall57damage = 0  # 总守卫之灵
# self.Aall66damage = 0  # 总护手
# self.Aall81damage = 0  # 总回血之心

def agfx(ss:game_main):
    mm = (ss.AHP / ss.Amax_HP) * 100 if ss.Amax_HP > 0 else 0
    messagebox.showinfo("伤害",f"主伤害:{ss.Aalldamage},"
                               f"吸血:{ss.Aalllifesteal},"
                               f"末世:{ss.Aall42damage},"
                               f"宗师:{ss.Aall45damage},"
                               f"红莲:{ss.Aall59damage},"
                               f"血手:{ss.Aall60damage},"
                               f"烈火:{ss.Aall61damage},"
                               f"破盾:{ss.Aall63damage},"
                               f"野区精灵:{ss.Aall64damage},"
                               f"回响之杖:{ss.Aall79damage},"
                               f"马超:{ss.Aall2damage},"
                               f"鲁班:{ss.Aall6damage},"
                               f"马可:{ss.Aall8damage},"
                               f"诸葛:{ss.Aall15damage},"
                               f"虞姬:{ss.Aall21damage},"
                               f"百里:{ss.Aall23damage},"
                               f"公孙离:{ss.Aall24damage},"
                               f"达摩:{ss.Aall25damage},"
                               f"老虎:{ss.Aall27damage},"
                               f"橘子:{ss.Aall28damage},"
                               f"玄策:{ss.Aall31damage},"
                               f"反甲:{ss.Aall35damage},"
                               f"霸者:{ss.Aall43damage},"
                               f"绝望:{ss.Aall55damage},"
                               f"守卫之灵:{ss.Aall57damage},"
                               f"护手:{ss.Aall66damage},"
                               f"回血之心:{ss.Aall81damage},"
                               f"当前血量百分比:{mm:.2f}")
def bgfx(ss:game_main):
    mm2 = (ss.BHP / ss.Bmax_HP) * 100 if ss.Bmax_HP > 0 else 0
    messagebox.showinfo("伤害",f"主伤害:{ss.Balldamage},"
                               f"吸血:{ss.Balllifesteal},"
                               f"末世:{ss.Ball42damage},"
                               f"宗师:{ss.Ball45damage},"
                               f"红莲:{ss.Ball59damage},"
                               f"血手:{ss.Ball60damage},"
                               f"烈火:{ss.Ball61damage},"
                               f"破盾:{ss.Ball63damage},"
                               f"野区精灵:{ss.Ball64damage},"
                               f"回响之杖:{ss.Ball79damage},"
                               f"马超:{ss.Ball2damage},"
                               f"鲁班:{ss.Ball6damage},"
                               f"马可:{ss.Ball8damage},"
                               f"诸葛:{ss.Ball15damage},"
                               f"虞姬:{ss.Ball21damage},"
                               f"百里:{ss.Ball23damage},"
                               f"公孙离:{ss.Ball24damage},"
                               f"达摩:{ss.Ball25damage},"
                               f"老虎:{ss.Ball27damage},"
                               f"橘子:{ss.Ball28damage},"
                               f"玄策:{ss.Ball31damage},"
                               f"反甲:{ss.Ball35damage},"
                               f"霸者:{ss.Ball43damage},"
                               f"绝望:{ss.Ball55damage},"
                               f"守卫之灵:{ss.Ball57damage},"
                               f"护手:{ss.Ball66damage},"
                               f"回血之心:{ss.Ball81damage},"
                               f"当前血量百分比:{mm2:.2f},")
