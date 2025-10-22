from flask import Flask, render_template, request, jsonify
import json
import os
import re

app = Flask(__name__)

# Simple chatbot responses
def get_bot_response(user_message):
    user_message = user_message.lower()
    
    # Define some basic responses
    responses = {
        "hola": "¡Hola! ¿En qué puedo ayudarte hoy?",
        "buenos dias": "¡Buenos días! ¿En qué puedo ayudarte?",
        "buenas dias": "¡Buenos días! ¿En qué puedo ayudarte?",
        "buenas tardes": "¡Buenas tardes! ¿En qué puedo ayudarte?",
        "buenas noches": "¡Buenas noches! ¿En qué puedo ayudarte?",
        "como estas": "Estoy bien, gracias por preguntar. ¿Y tú?",
        "como estás": "Estoy bien, gracias por preguntar. ¿Y tú?",
        "adios": "¡Hasta luego! Que tengas un buen día.",
        "adiós": "¡Hasta luego! Que tengas un buen día.",
        "gracias": "De nada, ¡estoy para ayudarte!",
        "por favor": "¡Claro! Estoy aquí para ayudarte. ¿Qué necesitas saber?",
        "ayuda": "Puedo ayudarte con información sobre nuestros productos, horarios de atención, o cualquier duda que tengas.",
        "ayudame": "Puedo ayudarte con información sobre nuestros productos, horarios de atención, o cualquier duda que tengas.",
        "ayúdame": "Puedo ayudarte con información sobre nuestros productos, horarios de atención, o cualquier duda que tengas.",
        "productos": "Ofrecemos una amplia variedad de productos de salud y bienestar. ¿Te gustaría saber más sobre algún producto específico?",
        "producto": "Ofrecemos una amplia variedad de productos de salud y bienestar. ¿Te gustaría saber más sobre algún producto específico?",
        "contacto": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "telefono": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "teléfono": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "horario": "Nuestro horario de atención es de lunes a viernes de 9:00 a 18:00 horas.",
        "atencion": "Nuestro horario de atención es de lunes a viernes de 9:00 a 18:00 horas.",
        "atención": "Nuestro horario de atención es de lunes a viernes de 9:00 a 18:00 horas.",
        "precio": "Los precios de nuestros productos varían según el tipo y marca. Puedes ver los precios detallados en la sección de productos.",
        "costo": "Los precios de nuestros productos varían según el tipo y marca. Puedes ver los precios detallados en la sección de productos.",
        "envio": "Ofrecemos envíos a nivel nacional con tiempos de entrega de 24 a 48 horas hábiles.",
        "envío": "Ofrecemos envíos a nivel nacional con tiempos de entrega de 24 a 48 horas hábiles.",
        "entrega": "Ofrecemos envíos a nivel nacional con tiempos de entrega de 24 a 48 horas hábiles.",
        "devolucion": "Aceptamos devoluciones dentro de los 30 días siguientes a la compra, siempre que el producto esté en condiciones originales.",
        "devolución": "Aceptamos devoluciones dentro de los 30 días siguientes a la compra, siempre que el producto esté en condiciones originales.",
        "devolver": "Aceptamos devoluciones dentro de los 30 días siguientes a la compra, siempre que el producto esté en condiciones originales.",
        "devoluciones": "Aceptamos devoluciones dentro de los 30 días siguientes a la compra, siempre que el producto esté en condiciones originales.",
        "reembolso": "Aceptamos devoluciones dentro de los 30 días siguientes a la compra, siempre que el producto esté en condiciones originales.",
        "promocion": "Consulta nuestra sección de promociones para ver los productos con descuento actualmente disponibles.",
        "promoción": "Consulta nuestra sección de promociones para ver los productos con descuento actualmente disponibles.",
        "oferta": "Consulta nuestra sección de promociones para ver los productos con descuento actualmente disponibles.",
        "atencion al cliente": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "atención al cliente": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "servicio al cliente": "Puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "ayuda con pedido": "Para consultas sobre tu pedido, puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "estado de pedido": "Para consultar el estado de tu pedido, puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "seguimiento": "Para consultar el estado de tu pedido, puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "tracking": "Para consultar el estado de tu pedido, puedes contactarnos por email en atencion@saludperfecta.com o por teléfono al +51 987 654 321.",
        "pago": "Aceptamos diversos métodos de pago, incluyendo tarjetas de crédito, débito y transferencia bancaria. Todos los pagos son seguros.",
        "metodos de pago": "Aceptamos diversos métodos de pago, incluyendo tarjetas de crédito, débito y transferencia bancaria. Todos los pagos son seguros.",
        "métodos de pago": "Aceptamos diversos métodos de pago, incluyendo tarjetas de crédito, débito y transferencia bancaria. Todos los pagos son seguros.",
        "seguridad": "Tus datos personales y de pago están completamente seguros con nosotros. Usamos encriptación SSL y seguimos estrictos protocolos de seguridad.",
        "privacidad": "Garantizamos la privacidad y protección de tus datos personales según la ley de protección de datos vigente."
    }
    
    # Normalize the user message for better matching
    normalized_message = re.sub(r'[^\w\s]', ' ', user_message.lower())
    
    # Sort keys by length (descending) for more specific matches first
    sorted_keys = sorted(responses.keys(), key=len, reverse=True)
    
    # Check if the user message matches any predefined responses
    for key in sorted_keys:
        if key in normalized_message:
            return responses[key]
    
    # Default response if no match is found
    return "Lo siento, no entiendo tu mensaje. ¿Podrías reformularlo o preguntarme algo sobre nuestros productos de salud?"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')
    bot_response = get_bot_response(user_message)
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)