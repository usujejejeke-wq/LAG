import os

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
# Opcional: ID de tu servidor para que el comando aparezca al instante
GUILD_ID = os.getenv("GUILD_ID")

# ==========================================================
#  RELLENA ESTOS IDs  (Discord > Ajustes > Avanzado > Modo
#  desarrollador, luego clic derecho > Copiar ID)
# ==========================================================
CANALES = {
    "reglas_analisis": 1553857087489048808,
    "reglas_partidas": 1553856985160753182,
    "reglas": 1553220923841323028,
    "pedir_roll": 1580451393251053619,
    "fila1": 1553884512683827332,
    "fila2": 1553884550302539927,
    "fila3": 1553884639146541096,
}

ROLES = {
    "pc": 1553753903601033266,
    "movil": 1553753945443278938,
    "real_rank": 1553752000297177218,
    "v1": 1553753637224841307,
    "v2": 1553753685706940487,
}

COLOR = 0x8A2BE2  # morado
BANNER_URL = None  # pon aqui un link de imagen si quieres banner abajo


def c(nombre: str) -> str:
    return f"<#{CANALES[nombre]}>"


def r(nombre: str) -> str:
    return f"<@&{ROLES[nombre]}>"


def build_panel1() -> discord.Embed:
    texto = (
        "**Si eres nuevo y no sabes cómo empezar a jugar, lee esto rápido.**\n\n"
        "**Antes de jugar**\n"
        "Primero pásate por:\n\n"
        f"📜 {c('reglas_analisis')}\n"
        f"📜 {c('reglas_partidas')}\n"
        f"📜 {c('reglas')}\n\n"
        f"Ve a {c('pedir_roll')} y pide los que necesites:\n"
        f"{r('pc')} y {r('movil')}\n"
        f"{r('real_rank')} → Para 3v3, 4v4\n"
        f"{r('v1')} {r('v2')} → Roles temporales\n\n"
        "**Pide el rol dependiendo de lo que vayas a jugar.**\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "**PARA ENTRAR A PARTIDA**\n"
        "Entra a cualquier voz de **ESPERANDO** y usa una de estas filas:\n\n"
        f"{c('fila1')}\n"
        f"{c('fila2')}\n"
        f"{c('fila3')}\n\n"
        "Cuando tengas tu equipo listo, solo espera a que salga partida."
    )
    embed = discord.Embed(
        title="🌙 ¿CÓMO SE JUEGA EN LUNAR RANKING?",
        description=texto,
        color=COLOR,
    )
    if BANNER_URL:
        embed.set_image(url=BANNER_URL)
    embed.set_footer(text="LUNAR RANKING")
    return embed


def build_view(guild_id: int) -> discord.ui.View:
    """Botones tipo link que llevan directo al canal."""
    view = discord.ui.View()
    botones = [
        ("Reglas", "📜", "reglas"),
        ("Reglas análisis", "📜", "reglas_analisis"),
        ("Reglas partidas", "📜", "reglas_partidas"),
        ("Pedir roll", "🎭", "pedir_roll"),
        ("Fila 1", "⚔️", "fila1"),
        ("Fila 2", "⚔️", "fila2"),
        ("Fila 3", "⚔️", "fila3"),
    ]
    for label, emoji, key in botones:
        url = f"https://discord.com/channels/{guild_id}/{CANALES[key]}"
        view.add_item(discord.ui.Button(label=label, emoji=emoji, url=url))
    return view


class LunarBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=discord.Intents.default())

    async def setup_hook(self):
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
        else:
            await self.tree.sync()


bot = LunarBot()


@bot.tree.command(name="panel1", description="Envía el panel '¿Cómo se juega?' a un canal")
@app_commands.describe(canal="Canal donde se publicará el panel")
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
@app_commands.guild_only()
async def panel1(interaction: discord.Interaction, canal: discord.TextChannel):
    try:
        await canal.send(embed=build_panel1(), view=build_view(interaction.guild_id))
    except discord.Forbidden:
        await interaction.response.send_message(
            f"No tengo permisos para escribir en {canal.mention}.", ephemeral=True
        )
        return
    await interaction.response.send_message(
        f"✅ Panel enviado a {canal.mention}", ephemeral=True
    )


@panel1.error
async def panel1_error(interaction: discord.Interaction, error):
    if isinstance(error, app_commands.MissingPermissions):
        await interaction.response.send_message(
            "Solo administradores pueden usar este comando.", ephemeral=True
        )
    else:
        raise error


@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")


if not TOKEN:
    raise SystemExit("Falta la variable DISCORD_TOKEN")

bot.run(TOKEN)
