"""Run any gaitkeeper command with a MuJoCo window (or record an mp4).

  window: G1_VIEW=win   python3 g1_view.py run --onnx ... --config ... --mjcf ... --command 0.5,0,0 --seconds 40
  video:  G1_VIEW=video G1_VIDEO=out.mp4 MUJOCO_GL=egl python3 g1_view.py run ...

Env: G1_FPS (default 25), G1_DIST (camera distance, default 2.3),
     G1_REALTIME=0 to run faster than real time.
"""
import os
import sys


def _run():
    import mujoco
    import mujoco.viewer

    MODE = os.environ.get("G1_VIEW", "win")
    OUT = os.environ.get("G1_VIDEO", "g1_walk.mp4")
    FPS = float(os.environ.get("G1_FPS", "25"))
    mypid = os.getpid()
    orig_step = mujoco.mj_step
    st = {"viewer": None, "m": None, "ren": None, "cam": None,
          "d": None, "frames": [], "t_last": -9.0, "t0": None, "w0": 0.0}

    def newrun(m, d):
        st["m"] = m
        if MODE == "video":
            st["ren"] = mujoco.Renderer(m, 480, 640)
            cam = mujoco.MjvCamera()
            mujoco.mjv_defaultCamera(cam)
            cam.type = mujoco.mjtCamera.mjCAMERA_TRACKING
            cam.trackbodyid = m.body("pelvis").id
            cam.distance = float(os.environ.get("G1_DIST", "2.3"))
            cam.elevation, cam.azimuth = -12.0, 130.0
            st["cam"] = cam
        else:
            try:
                st["viewer"].close()
            except Exception:
                pass
            st["viewer"] = mujoco.viewer.launch_passive(m, d)

    def hooked(m, d, *a, **k):
        orig_step(m, d, *a, **k)
        if os.getpid() != mypid:
            return
        st["d"] = d
        if st["m"] is not m:
            newrun(m, d)
        if d.time - st["t_last"] < 1.0 / FPS:
            return
        st["t_last"] = d.time
        if MODE == "video":
            st["ren"].update_scene(d, camera=st["cam"])
            st["frames"].append(st["ren"].render())
        else:
            st["viewer"].sync()
            import time
            if st["t0"] is None:
                st["t0"], st["w0"] = d.time, time.monotonic()
            elif os.environ.get("G1_REALTIME", "1") == "1":
                ahead = st["w0"] + (d.time - st["t0"]) - time.monotonic()
                if ahead > 0:
                    time.sleep(ahead)

    mujoco.mj_step = hooked

    from gaitkeeper.cli import main

    try:
        rc = main(sys.argv[1:])
    except KeyboardInterrupt:
        print("\ninterrupted", flush=True)
        rc = 130

    if MODE == "video" and st["frames"]:
        import imageio.v2 as imageio
        imageio.mimsave(OUT, st["frames"], fps=int(FPS), macro_block_size=None)
        print(f"wrote {OUT}: {len(st['frames'])} frames, {len(st['frames']) / FPS:.1f} s")

    sys.stdout.flush()
    os._exit(rc)


if __name__ == "__main__":
    _run()