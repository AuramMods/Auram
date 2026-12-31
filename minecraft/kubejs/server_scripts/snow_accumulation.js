ServerEvents.loaded(event => {
  event.server.runCommandSilent('gamerule snowAccumulationHeight 0');
});
