import speedtest
import threading
import time

class SpeedTestWorker(threading.Thread):
    def __init__(self, callback_progress, callback_complete, callback_error):
        super().__init__()
        self.callback_progress = callback_progress
        self.callback_complete = callback_complete
        self.callback_error = callback_error
        self.daemon = True
        self._stop_event = threading.Event()

    def run(self):
        try:
            st = speedtest.Speedtest()
            
            # Step 1: Find best server (Ping)
            self.callback_progress("Finding best server...", 0.1)
            st.get_best_server()
            ping = st.results.ping
            self.callback_progress(f"Ping: {ping:.1f} ms", 0.2, {"ping": ping})
            
            # Step 2: Download Speed
            self.callback_progress("Measuring Download...", 0.3)
            # We simulate progress during download as the library is blocking
            # but we can try to get intermediate results if we were using custom threads.
            # For simplicity, we'll do the test and update.
            download_speed = st.download() / 1_000_000  # Convert to Mbps
            self.callback_progress(f"Download: {download_speed:.2f} Mbps", 0.6, {"download": download_speed})
            
            # Step 3: Upload Speed
            self.callback_progress("Measuring Upload...", 0.7)
            upload_speed = st.upload() / 1_000_000  # Convert to Mbps
            self.callback_progress(f"Upload: {upload_speed:.2f} Mbps", 0.9, {"upload": upload_speed})
            
            # Finalize
            results = st.results.dict()
            final_data = {
                "download": download_speed,
                "upload": upload_speed,
                "ping": ping,
                "server": results["server"]["name"],
                "location": f"{results['server']['cc']}, {results['server']['country']}",
                "timestamp": results["timestamp"]
            }
            
            self.callback_progress("Test Complete", 1.0)
            self.callback_complete(final_data)
            
        except Exception as e:
            self.callback_error(str(e))

    def stop(self):
        self._stop_event.set()
