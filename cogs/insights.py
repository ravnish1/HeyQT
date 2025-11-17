from discord.ext import commands
import discord

class Insights(commands.Cog):
    """Commands to analyze reactions and view server subscription (boost) insights."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command()
    async def hello(self, ctx: commands.Context):
        """
        Usage: !hello
        Makes the bot reply with a friendly greeting.
        """
        await ctx.send(f"Hello {ctx.author.mention}! 👋 I'm here to help!")

    @commands.command()
    async def reactions(self, ctx: commands.Context, message_id: int = None):
        """
        Usage: !reactions <message_id>
        Fetches a message in the current channel and lists each reaction emoji and its count.
        """
        if message_id is None:
            await ctx.send("Please provide a message ID (e.g., `!reactions 123456789`).")
            return

        try:
            message = await ctx.channel.fetch_message(message_id)
        except discord.NotFound:
            await ctx.send("Message not found in this channel.")
            return
        except discord.Forbidden:
            await ctx.send("I don't have permission to fetch that message.")
            return
        except Exception:
            await ctx.send("Could not fetch message. Make sure the ID is correct and in this channel.")
            return

        if message.reactions:
            lines = [f"{reaction.emoji}: {reaction.count} reactions" for reaction in message.reactions]
            report = "\n".join(lines)
            await ctx.send(f"Reactions for message {message_id}:\n{report}")
        else:
            await ctx.send("No reactions on that message!")

    @commands.command(name="subs")
    async def subs(self, ctx: commands.Context):
        """
        Usage: !subs
        Replies with the server's current boost (premium subscription) count.
        """
        guild = ctx.guild
        if guild is None:
            await ctx.send("This command only works in a server.")
            return

        boosts = getattr(guild, "premium_subscription_count", None)
        if boosts is None:
            # attribute should exist on Guild objects, but guard just in case
            await ctx.send("Could not determine server boost count.")
        else:
            await ctx.send(f"This server has {boosts} boost(s).")

async def setup(bot: commands.Bot):
    await bot.add_cog(Insights(bot))