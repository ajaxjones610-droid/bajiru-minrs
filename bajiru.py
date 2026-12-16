import argparse
import sys
import threading
import time
from TwitchChannelPointsMiner import TwitchChannelPointsMiner
from TwitchChannelPointsMiner.classes.entities.Streamer import StreamerSettings

parser = argparse.ArgumentParser()
parser.add_argument("--streamer", default="bajiru_en")
parser.add_argument("--seconds", type=int, default=18000)
args = parser.parse_args()


# 1. Stop cleanly after the requested duration
def auto_stop():
  time.sleep(args.seconds)
  print(
      f"\n[!] Reached {args.seconds}s limit for {args.streamer}. Shutting down"
      " cleanly..."
  )
  sys.exit(0)


threading.Thread(target=auto_stop, daemon=True).start()

# 2. Configure Miner
twitch_miner = TwitchChannelPointsMiner(
    username="computergeek619",
    streamer_settings=StreamerSettings(
        make_predictions=False,
        follow_raid=True,
        claim_drops=True,
    ),
)

# 3. Mine the target streamer
twitch_miner.mine([args.streamer])
