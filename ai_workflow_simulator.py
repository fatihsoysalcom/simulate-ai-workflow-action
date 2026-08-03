import sys

def simulate_ai_action(message: str) -> str:
    """
    Simulates an AI assistant processing a message and suggesting an action.
    This function represents a simplified AI capability that could be
    integrated into collaboration platforms like DingTalk or Feishu.
    """
    message_lower = message.lower()

    # --- AI Integration Concept Illustrated Here ---
    # In a real scenario, this would involve sophisticated NLP models,
    # machine learning, or calls to a dedicated AI service (e.g., DingTalk/Feishu AI APIs).
    # Here, we use simple keyword matching to demonstrate the core concept of
    # an AI interpreting textual input and suggesting an automated action
    # within a workflow, such as creating a task or scheduling a meeting.

    if "toplantı" in message_lower or "gündem" in message_lower: # meeting, agenda
        return "Takvime ekle: Yeni bir toplantı oluşturun ve katılımcıları davet edin."
    elif "görev" in message_lower or "yapılacak" in message_lower or "bitir" in message_lower: # task, to do, finish
        return "Görev oluştur: Bu mesajdan bir görev kartı oluşturun ve ilgili kişiye atayın."
    elif "soru" in message_lower or "yardım" in message_lower or "destek" in message_lower: # question, help, support
        return "Destek ekibine yönlendir: Bu soruyu ilgili destek kanalına iletin."
    elif "rapor" in message_lower or "veri" in message_lower or "analiz" in message_lower: # report, data, analysis
        return "Raporlama aracı başlat: İlgili verileri çekmek ve bir rapor oluşturmak için aracı başlatın."
    elif "onayla" in message_lower or "onay" in message_lower: # approve, approval
        return "Onay süreci başlat: Bir onay akışı başlatın ve ilgili yöneticilere bildirim gönderin."
    else:
        return "Yanıt taslağı oluştur: Mesajın içeriğine göre otomatik bir yanıt taslağı hazırlayın."

def main():
    print("DingTalk/Feishu AI Ekosistemleri Simülatörü")
    print("------------------------------------------")
    print("Bir mesaj girin (çıkmak için 'exit' yazın):")

    while True:
        try:
            user_input = input("\nMesajınız: ")
            if user_input.lower() == 'exit':
                break

            suggested_action = simulate_ai_action(user_input)
            print(f"\nAI Asistanı Önerisi: {suggested_action}")
            print("---")

        except EOFError: # Handle Ctrl+D
            break
        except KeyboardInterrupt: # Handle Ctrl+C
            print("\nÇıkılıyor...")
            break

if __name__ == "__main__":
    main()
