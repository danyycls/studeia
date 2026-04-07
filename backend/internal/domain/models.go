package domain

type GenerateStudyPlanRequest struct {
	EditalText string `json:"edital_text" validate:"required"`
}

type GenerateSubtopicRequest struct {
	Topic    string `json:"topic" validate:"required"`
	Subtopic string `json:"subtopic" validate:"required"`
}

type QuestionOptions struct {
	A string `json:"A"`
	B string `json:"B"`
	C string `json:"C"`
	D string `json:"D"`
}

type Question struct {
	Question      string          `json:"question"`
	Options       QuestionOptions `json:"options"`
	CorrectAnswer string          `json:"correct_answer"`
	Explanation   string          `json:"explanation"`
}

type SubtopicContentResponse struct {
	Summary  string   `json:"summary"`
	Question Question `json:"question"`
}

type StudyPlanSubtopic struct {
	Name     string   `json:"name"`
	Summary  string   `json:"summary"`
	Question Question `json:"question"`
}

type StudyPlanTopic struct {
	Name      string              `json:"name"`
	Subtopics []StudyPlanSubtopic `json:"subtopics"`
}

type StudyPlanSubject struct {
	Name   string           `json:"name"`
	Topics []StudyPlanTopic `json:"topics"`
}

type StudyPlanResponse struct {
	Subjects []StudyPlanSubject `json:"subjects"`
}
