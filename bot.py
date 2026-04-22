import asyncio
import random
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8234247518:AAHGnspkPixf9ymH49xQcwzXvlxBo0YfTjg"

bot = Bot(token=TOKEN)
dp = Dispatcher()

players = {}
roles = {}
game_started = False

available_roles = [
    "Mafia", "Doctor", "Detective", "Joker",
    "Witch", "Bodyguard", "Hacker", "Spy"
]

@dp.message(Command("start"))
async def start(msg: types.Message):
    await msg.answer("🕹 Mafia o‘yiniga xush kelibsiz!\n/join bosib qo‘shiling")

@dp.message(Command("join"))
async def join(msg: types.Message):
    global players
    if game_started:
        await msg.answer("O‘yin boshlangan!")
        return

    players[msg.from_user.id] = msg.from_user.full_name
    await msg.answer(f"{msg.from_user.full_name} o‘yinga qo‘shildi!")

@dp.message(Command("players"))
async def show_players(msg: types.Message):
    if not players:
        await msg.answer("Hech kim qo‘shilmagan")
        return

    text = "👥 O‘yinchilar:\n"
    for p in players.values():
        text += f"- {p}\n"
    await msg.answer(text)

@dp.message(Command("startgame"))
async def start_game(msg: types.Message):
    global game_started, roles

    if len(players) < 4:
        await msg.answer("Kamida 4 odam kerak!")
        return

    game_started = True
    shuffled = list(players.keys())
    random.shuffle(shuffled)

    roles_list = available_roles.copy()
    random.shuffle(roles_list)

    roles = {}
    for i, player_id in enumerate(shuffled):
        role = roles_list[i % len(roles_list)]
        roles[player_id] = role

        try:
            await bot.send_message(player_id, f"🎭 Sizning rolingiz: {role}")
        except:
            pass

    await msg.answer("🎮 O‘yin boshlandi! Hammaga role yuborildi")

@dp.message(Command("role"))
async def my_role(msg: types.Message):
    role = roles.get(msg.from_user.id)
    if role:
        await msg.answer(f"Siz: {role}")
    else:
        await msg.answer("Siz o‘yinda emassiz")

@dp.message(Command("end"))
async def end_game(msg: types.Message):
    global players, roles, game_started
    players = {}
    roles = {}
    game_started = False
    await msg.answer("🛑 O‘yin tugadi")

@dp.message()
async def game_logic(msg: types.Message):
    if not game_started:
        return

    role = roles.get(msg.from_user.id)

    if role == "Joker":
        if "aldadim" in msg.text.lower():
            await msg.answer("🃏 Joker yutishga yaqin!")

    elif role == "Hacker":
        if "blok" in msg.text.lower():
            await msg.answer("💻 Hacker kimnidir blokladi!")

    elif role == "Spy":
        mafia_players = [p for p, r in roles.items() if r == "Mafia"]
        if mafia_players:
            await msg.answer("👁 Mafia mavjud... hushyor bo‘ling")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())