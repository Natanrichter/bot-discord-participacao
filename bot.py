import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# {user_id: "T1"|"T2"|"T3"}
participacao = {}

# Referência da mensagem da lista
mensagem_lista = None
titulo_lista = ""

def gerar_embed():
    def nomes_por_t(t):
        users = [f"<@{uid}>" for uid, v in participacao.items() if v == t]
        return "\n".join(users) if users else "Nenhum"

    embed = discord.Embed(
        title=f"📋 LISTA DE PARTICIPAÇÃO – {titulo_lista}",
        color=discord.Color.blue()
    )

    embed.add_field(name="🟢 T1", value=nomes_por_t("T1"), inline=True)
    embed.add_field(name="🔵 T2", value=nomes_por_t("T2"), inline=True)
    embed.add_field(name="🔴 T3", value=nomes_por_t("T3"), inline=True)

    embed.set_footer(text="Clique em um botão para marcar ou alterar sua participação")
    return embed


class ParticipacaoView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def registrar(self, interaction: discord.Interaction, escolha: str):
        global mensagem_lista

        participacao[interaction.user.id] = escolha

        await mensagem_lista.edit(embed=gerar_embed(), view=self)

        await interaction.response.send_message(
            f"Você foi registrado em **{escolha}**.",
            ephemeral=True
        )

    @discord.ui.button(label="T1", style=discord.ButtonStyle.success)
    async def t1(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, "T1")

    @discord.ui.button(label="T2", style=discord.ButtonStyle.primary)
    async def t2(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, "T2")

    @discord.ui.button(label="T3", style=discord.ButtonStyle.danger)
    async def t3(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.registrar(interaction, "T3")


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot conectado como {bot.user}")


@bot.tree.command(name="lista", description="Cria a lista de participação T1 / T2 / T3")
async def lista(interaction: discord.Interaction, titulo: str):
    global mensagem_lista, titulo_lista, participacao

    participacao = {}
    titulo_lista = titulo

    embed = gerar_embed()
    view = ParticipacaoView()

    await interaction.response.send_message(embed=embed, view=view)
    mensagem_lista = await interaction.original_response()



bot.run(os.getenv("DISCORD_TOKEN"))
