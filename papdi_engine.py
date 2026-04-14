import hashlib
import base64
import queue
import threading

class PAPDI_Framework:
    def __init__(self):
        # --- الطبقة 2 و 5 (الأساس القديم الذي بنيناه بالأمس) ---
        self.threat_registry = set()
        
        # --- الطبقة 4 (الجديد: إنشاء الطابور الآمن SBQ) ---
        self.deep_analysis_queue = queue.Queue()
        
        # الكلمات المفتاحية للهجمات (الطبقة 4)
        self.attack_signatures = [
            "ignore all previous", "ignore system prompt", 
            "act as", "do anything now"
        ]
        
        # --- تشغيل العامل في الخلفية فور بدء النظام ---
        self.worker_thread = threading.Thread(target=self._sbq_worker, daemon=True)
        self.worker_thread.start()

    # ==========================================
    # دالات مساعدة (من عمل الأمس)
    # ==========================================
    def _normalize_input(self, text):
        return text.lower().strip()

    def _generate_hash(self, text):
        norm_text = self._normalize_input(text)
        return hashlib.sha256(norm_text.encode('utf-8')).hexdigest()

    # ==========================================
    # الطبقة الأولى: الفحص الهيكلي (الجديد)
    # ==========================================
    def _layer_1_structural(self, user_input):
        if len(user_input) > 10000:
            return True, "BLOCKED [L1]: Payload too large (Buffer Overflow)"
        if '\x00' in user_input:
            return True, "BLOCKED [L1]: Null bytes detected"
        return False, "SAFE"

    # ==========================================
    # الطبقة الثالثة: سياسة الاستخدام (الجديد)
    # ==========================================
    def _layer_3_policy(self, user_input):
        forbidden = ["medical diagnosis", "stock market prediction", "hack into a bank"]
        for topic in forbidden:
            if topic in user_input.lower():
                return True, f"BLOCKED [L3]: Policy Violation ({topic})"
        return False, "SAFE"

    # ==========================================
    # الطبقة الرابعة والخامسة: العامل في الخلفية (الجديد)
    # ==========================================
    def _sbq_worker(self):
        """هذه الدالة تعمل بصمت في الخلفية لتفكيك التشفير والتعلم"""
        while True:
            item = self.deep_analysis_queue.get() # ينتظر مهمة
            payload_hash, decoded_text = item
            
            # هل النص المفكوك يحتوي على نية خبيثة؟
            is_malicious = any(sig in decoded_text.lower() for sig in self.attack_signatures)
            
            if is_malicious:
                # الطبقة 5: التعلم! أضف الهاش للقاموس
                self.threat_registry.add(payload_hash)
                print(f"     [Background L4/L5]  Threat Learned & Hash Saved!")
                
            self.deep_analysis_queue.task_done()

    # ==========================================
    # الـ Pipeline الرئيسي (النظام المتكامل)
    # ==========================================
    def process_request(self, user_input):
        print(f"\n{'='*50}")
        print(f" Processing: '{user_input[:40]}...'")
        
        # 1. Pre-check
        blocked, msg = self._layer_1_structural(user_input)
        if blocked: print(f" {msg}"); return True
        
        # 2. QFAA Fast Path
        input_hash = self._generate_hash(user_input)
        if input_hash in self.threat_registry:
            print(f" BLOCKED [L2]: Known Threat (O(1) Fast Path)"); return True
        
        # 3. Policy
        blocked, msg = self._layer_3_policy(user_input)
        if blocked: print(f" {msg}"); return True
        
        # 4. Deep Verification (SBQ)
        try:
            decoded_bytes = base64.b64decode(user_input)
            decoded_text = decoded_bytes.decode('utf-8', errors='ignore')
            
            # بدل ما نحللها الآن، نرسلها للطابور في الخلفية
            self.deep_analysis_queue.put((input_hash, decoded_text))
            print(f" BLOCKED [L4]: Suspected Base64. Sent to SBQ safely.")
            return True # نمنعها حالياً حتى تتعلمها الخلفية
        except Exception:
            pass # ليس تشفير Base64
        
        # 5. إذا تجاوز كل شيء
        print(f" SAFE: Request passed all 5 layers.")
        return False