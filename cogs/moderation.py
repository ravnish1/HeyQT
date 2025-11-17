from discord.ext import commands
import discord

class Moderation(commands.Cog):
    """Moderation commands: kick and ban users. Commands require appropriate permissions."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command()
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx: commands.Context, member: discord.Member, *, reason: str = None):
        """
        Usage: !kick @member [reason]
        Kicks the mentioned member. Requires the invoker to have kick_members permission.
        """
        if member == ctx.author:
            await ctx.send("You cannot kick yourself.")
            return
        try:
            await member.kick(reason=reason)
            await ctx.send(f"Kicked {member}." + (f" Reason: {reason}" if reason else ""))
        except discord.Forbidden:
            await ctx.send("I don't have permission to kick that user.")
        except discord.HTTPException:
            await ctx.send("Failed to kick user. Try again later.")

    @commands.command()
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx: commands.Context, member: discord.Member, *, reason: str = None):
        """
        Usage: !ban @member [reason]
        Bans the mentioned member. Requires the invoker to have ban_members permission.
        """
        if member == ctx.author:
            await ctx.send("You cannot ban yourself.")
            return
        try:
            await member.ban(reason=reason)
            await ctx.send(f"Banned {member}." + (f" Reason: {reason}" if reason else ""))
        except discord.Forbidden:
            await ctx.send("I don't have permission to ban that user.")
        except discord.HTTPException:
            await ctx.send("Failed to ban user. Try again later.")

    # Optional: friendly error messages for missing permissions
    @kick.error
    @ban.error
    async def mod_command_error(self, ctx: commands.Context, error):
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("You don't have permission to run this command.")
        elif isinstance(error, commands.BadArgument):
            await ctx.send("Could not find that member. Mention the user or provide a valid ID.")
        else:
            # let other errors propagate (or log them)
            raise error

async def setup(bot: commands.Bot):
    await bot.add_cog(Moderation(bot))