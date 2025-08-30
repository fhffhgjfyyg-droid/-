import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

colors = {
    "🖤 Shadow | Black": "Shadow",
    "💛 Gold | Yellow": "Gold",
    "❤️ Crimson | Red": "Crimson",
    "💙 Midnight | Blue": "Midnight",
    "💚 Matcha | Olive": "Matcha",
    "🤍 Desert | Sandy": "Desert",
    "💜 Twilight | Magenta": "Twilight"
}

class ColorSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label=name, description=f"اختر {name}", emoji=emoji[0])
            for emoji, name in [(k.split(" ", 1)[0], k.split(" ", 1)[1]) for k in colors.keys()]
        ]
        super().__init__(
            placeholder="🎨 اختر لونك المفضل",
            min_values=1,
            max_values=1,
            options=options
        )

    async def callback(self, interaction: discord.Interaction):
        role_name = self.values[0].split(" | ")[0].strip()
        role = discord.utils.get(interaction.guild.roles, name=role_name)
        if role:
            roles_to_remove = [discord.utils.get(interaction.guild.roles, name=r) for r in colors.values()]
            await interaction.user.remove_roles(*[r for r in roles_to_remove if r in interaction.user.roles])
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ تم إعطاؤك اللون **{role.name}**", ephemeral=True)
        else:
            await interaction.response.send_message("❌ الرول ده مش موجود في السيرفر.", ephemeral=True)

class ColorView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(ColorSelect())

@bot.tree.command(name="new-colors", description="إنشاء رسالة ألوان للاختيار")
@app_commands.checks.has_permissions(administrator=True)
async def new_colors(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🎨 اختر لونك المفضل",
        description="اختار اللون اللي يعجبك من القايمة تحت 👇",
        color=discord.Color.random()
    )
    await interaction.response.send_message(embed=embed, view=ColorView())

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ البوت جاهز: {bot.user}")

bot.run("YOUR_BOT_TOKEN")
